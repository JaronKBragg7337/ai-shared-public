"""Second derivations. No imports from the simulator. Simulation result, not proven physically."""
from cmath import exp
from math import isclose, pi, sqrt


def agree(x, y):
    if not isclose(x, y, rel_tol=1e-10, abs_tol=1e-10):
        raise AssertionError(f"Independent values disagree: {x} vs {y}")


def residual_heat(load, conductance_ratio, approach_fraction):
    """Solve heat sent = conductance times remaining end gap, with bypass."""
    lo, hi = approach_fraction*load, load
    for _ in range(54):
        remain = (lo+hi)/2
        if load-remain > conductance_ratio*remain:
            lo = remain
        else:
            hi = remain
    return (lo+hi)/2


def thermal_power(size, hot=343.15, capacity=1., extra_pump=1.35,
                  overlap=1., heater=.90, gap=5.):
    span = (hot-293.15)*capacity
    returning = residual_heat(span, size, gap*capacity/span)
    rejected = overlap*returning + (1-overlap)*span
    useful = (363.15-hot)*capacity
    return (useful+rejected)/heater + .60 + extra_pump*size


def darcy(duty, mu=.012, flow=.00004, diameter=.02, length=100., lift=5.,
          eta=.65, running=1.6, rho=1000.):
    """Use Darcy-Weisbach and f=64/Re for fully developed laminar flow."""
    cross = pi*(diameter/2)**2
    speed = flow/(cross*duty)
    re = rho*speed*diameter/mu
    f = 64/re
    head = lift + f*(length/diameter)*speed**2/(2*9.81)
    power_on = rho*9.81*head*speed*cross/eta + running
    return duty*power_on


def fresnel(ratio, phase):
    """Add the two complex reflections, summing the internal bounces."""
    mid = sqrt(ratio)
    a = (1.-mid)/(1.+mid)
    b = (mid-ratio)/(mid+ratio)
    delay = exp(2j*phase)
    return 1.-abs((a+b*delay)/(1.+a*b*delay))**2


def useful_wave(optical, layer, spectrum, ratio, attenuation, scale):
    output = 0.
    for sample, share in spectrum:
        phase = pi*sample*scale/(3.9 if optical else 2.) if layer else 0.
        passed = share*fresnel(ratio,phase)*(1-attenuation if layer else 1.)
        if optical:
            # Photon throughput -> charge per second -> electrical power.
            if sample >= 1.1:
                charge = 1.602176634e-19
                photons = 100*passed*.90/(sample*charge)
                output += photons*.86*charge*.65
        else:
            output += 125*.80*passed*.65
    return output*.96


def meter(d, n, s, extra=0.):
    """Derive supply from measured outputs over running and idle intervals."""
    k = n*s.transfer*d**(1-s.exponent)
    drain = residual_heat(s.span, k, s.gap)
    hot_loss = s.overlap*drain+(1-s.overlap)*s.span
    heat_in = (s.hold+hot_loss)/s.heater
    peak_flow = 1/d
    pump_while_running = (s.friction+n*s.drag)*peak_flow**2
    running = d*(s.overhead+pump_while_running)
    return heat_in+running+s.collection+s.separation+s.treatment+extra


def size_for_time(d,s):
    """Closed-form minimum on each constant-duty slice including both endpoints."""
    k = s.transfer*d**(1-s.exponent)
    if k == 0 or s.overlap == 0:
        return 0.
    cap = min(6., (1/s.gap-1)/k)
    if s.drag == 0:
        return cap
    root = sqrt(s.span*s.overlap*d/(s.heater*s.drag*k))-1/k
    return min(cap,max(0.,root))


def near_continuous_minimum(s):
    """Compare against the grid using 100 times finer duty and analytic size."""
    def point(i):
        d = i/10000
        n = size_for_time(d,s)
        return (meter(d,n,s),d,n)
    return min(point(i) for i in range(2500,10001))


def threshold(base, change, site):
    """Find overlap where two fixed designs draw the same energy."""
    from dataclasses import replace
    def difference(o):
        s = replace(site,overlap=o)
        return meter(*base,s)-meter(*change,s)
    a,b = difference(0.), difference(1.)
    return None if abs(b-a)<1e-12 else -a/(b-a)


def switching_saving(d,n,s,miss,false_on,fee):
    """Time-weight three event types instead of rebuilding the process ledger."""
    from dataclasses import replace
    hot = replace(s,overlap=1.)
    cold = replace(s,overlap=0.)
    skipped_when_cold = (1-s.overlap)*(1-false_on)
    skipped_when_hot = s.overlap*miss
    cold_benefit = meter(d,n,cold)-meter(d,0.,cold)
    hot_cost = meter(d,0.,hot)-meter(d,n,hot)
    return skipped_when_cold*cold_benefit-skipped_when_hot*hot_cost-fee


def timing_trials(noise):
    """Enumerate both words and both extremes of each bounded reading error."""
    decisions = []
    for first,second in ((40,60),(60,40)):
        for u in (-noise,noise):
            for v in (-noise,noise):
                diff = .75*second+v - (.75*first+u)
                decisions.append(diff*(second-first)>0)
    return all(decisions)
