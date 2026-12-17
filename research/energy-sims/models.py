"""Simulation result, not proven physically. Site energy, no free recovery."""
from dataclasses import dataclass
from math import cos, fsum, isclose, isfinite, log, pi, sqrt

LABEL = "simulation result, not proven physically"


def require(condition, why):
    if not condition:
        raise ValueError(why)


def pos(*args):
    require(all(isfinite(x) and x > 0 for x in args), "positive finite values required")


def nonneg(*args):
    require(all(isfinite(x) and x >= 0 for x in args), "nonnegative finite values required")


def unit(*args):
    require(all(0 <= x <= 1 for x in args), "fraction outside [0,1]")


def ledger(units, supply, output, other, **measures):
    """Explicit loss channels only. No residual or catch-all balancing term."""
    nonneg(*supply.values(), output, *other.values())
    incoming = fsum(supply.values())
    pos(incoming)
    outgoing = output + fsum(other.values())
    require(isclose(incoming, outgoing, rel_tol=1e-11, abs_tol=1e-11), "unbalanced energy")
    unit(output / incoming)
    require(all(isfinite(x) for x in measures.values()), "non-finite measurement")
    return dict(unit=units, inputs=supply, total_in=incoming, useful=output,
                other_outputs=other, efficiency=output/incoming,
                residual=incoming-outgoing, measures=measures)


def exchange(span, ntu, cold, hot, approach, overlap=1.0):
    """Matched steady heat capacity rates. Bypass at minimum temperature gap."""
    pos(span, cold, hot-cold, approach)
    nonneg(ntu)
    unit(overlap, approach/(hot-cold))
    gap = hot-cold
    eff = min(ntu/(1+ntu), 1-approach/gap)
    hot_exit = hot - eff*gap
    cold_exit = cold + eff*gap
    require(min(hot_exit-cold, hot-cold_exit) >= approach-1e-10, "pinch")
    # T_c * S_gen; also valid for temperatures normalized by the reference.
    destroyed = overlap*span*cold/gap * (log(hot_exit/hot) + log(cold_exit/cold))
    require(destroyed >= -1e-10, "negative entropy generation")
    recovered = span*eff*overlap
    return dict(recovered=recovered, drain=span-recovered, effectiveness=eff,
                remaining_gap=hot-cold_exit, exergy_destroyed=max(0., destroyed))


def thermal(ntu=0., *, hot=343.15, capacity=1., extra_pump=1.35,
            overlap=1., heater=.90, gap=5.):
    """Heating line. Site power in kW, equal mass through both sides."""
    cold, target = 293.15, 363.15
    pos(capacity, heater, target-hot)
    nonneg(extra_pump)
    unit(heater)
    x = exchange(capacity*(hot-cold), ntu, cold, hot, gap, overlap)
    delivered = capacity*(target-hot)
    gross = capacity*(target-cold)
    purchased = (gross-x["recovered"])/heater
    pumps = .60 + extra_pump*ntu
    return ledger("kW", dict(heater=purchased, pumps=pumps), delivered,
                  dict(drain=x["drain"], heater_loss=purchased*(1-heater),
                       pump_dissipation=pumps), **x)


def hydraulic(duty, *, mu=.012, flow=.00004, diameter=.02, length=100.,
              lift=5., eta=.65, running=1.6, rho=1000.):
    """Viscous liquid, fixed average flow. No free work from slowing delivery."""
    pos(mu, flow, diameter, length, lift, eta, rho, duty)
    unit(eta, duty)
    nonneg(running)
    peak = flow/duty
    reynolds = 4*rho*peak/(pi*mu*diameter)
    require(reynolds < 2000., "outside the laminar model")
    dp = 128*mu*length*peak/(pi*diameter**4)
    useful, friction = rho*9.81*lift*flow, dp*flow
    motor = (useful+friction)/eta
    aux = running*duty
    return ledger("W average", dict(pump=motor, overhead=aux), useful,
                  dict(pipe_heat=friction, motor_loss=motor*(1-eta), overhead=aux),
                  duty=duty, reynolds=reynolds, pressure_loss_pa=dp,
                  volume_litres_hour=flow*3600000)


def transmission(ratio, phase):
    """Normal incidence, real media, geometric-mean quarter-wave layer."""
    pos(ratio)
    return 1/(1+(ratio-1)**2/(4*ratio)*cos(phase)**2)


MECH = ((.80, .20), (1., .60), (1.20, .20))
LIGHT = ((.85, .15), (1.4, .20), (1.8, .25), (2.25, .25), (3., .15))


def wave(kind, layer, *, ratio=None, scale=1., attenuation=None, spectrum=None,
         collection=.86, voltage=.65, bandgap=1.1):
    """Each bin is a fraction of INCIDENT POWER. No coherent mixing between bins."""
    require(kind in ("vibration", "light"), "unknown wave")
    optical = kind == "light"
    if spectrum is None:
        spectrum = LIGHT if optical else MECH
    if ratio is None:
        ratio = 3.5 if optical else 9.
    if attenuation is None:
        attenuation = .035 if optical else .08
    pos(scale, ratio, bandgap)
    unit(attenuation, collection, voltage/bandgap)
    require(isclose(fsum(w for _, w in spectrum), 1., abs_tol=1e-12,
                    rel_tol=0.), "spectral weights must sum to one")
    # Light energy in eV, or mechanical frequency divided by design frequency.
    target = 1.95 if optical else 1.
    source = 100. if optical else 125.
    losses = dict(source_loss=source-100., reflected=0., insertion=0.,
                  unabsorbed=0., conversion_heat=0., controls=0.)
    gross = 0.
    for freq, weight in spectrum:
        pos(freq)
        unit(weight)
        theta = pi/2*scale*freq/target if layer else 0.
        transfer = transmission(ratio, theta)
        unit(transfer)
        through = 100*weight*transfer
        losses["reflected"] += 100*weight*(1-transfer)
        penalty = through*attenuation if layer else 0.
        losses["insertion"] += penalty
        available = through-penalty
        if optical:
            absorbed = .90*available if freq >= bandgap else 0.
            losses["unabsorbed"] += available-absorbed
            made = absorbed*collection*voltage/freq
        else:
            absorbed = available
            made = absorbed*.65
        require(0 <= made <= absorbed, "conversion above absorbed energy")
        losses["conversion_heat"] += absorbed-made
        gross += made
    losses["controls"] = .04*gross
    return ledger("W", {"incident_light" if optical else "drive_electricity": source},
                  gross-losses["controls"], losses, gross=gross, incident=100.)

@dataclass(frozen=True)
class Site:
    """Assumptions in MJ per kg of dry matter, wet feed. No reaction kinetics."""
    feed: float = 22.
    fraction: float = .60       # usable chemical energy / incoming chemical energy
    collection: float = .8      # collection and conditioning
    separation: float = .7
    treatment: float = .3
    span: float = 6.            # recoverable sensible heat demand, before limits
    hold: float = .75           # other process heat, never recovered
    heater: float = .90
    transfer: float = 1.        # fraction of clean conductance remaining
    overlap: float = .90        # simultaneous hot and cold flow fraction
    exponent: float = 0.        # conductance variation as flow rises
    friction: float = .12       # circulation in base piping at full duty
    drag: float = .20           # added pumping cost per unit of clean exchanger
    overhead: float = 1.6       # fixed while running
    gap: float = .10            # minimum approach / available temperature span

    def __post_init__(self):
        unit(self.heater, self.fraction, self.transfer, self.overlap,
             self.exponent, self.gap)
        pos(self.feed, self.span, self.heater, self.gap)
        nonneg(self.collection, self.separation, self.treatment, self.hold,
               self.friction, self.drag, self.overhead)


REF = Site()
BASE = (.40, 1.25)
DUTIES = tuple(i/100 for i in range(25, 101))
SIZES = tuple(i/20 for i in range(121))


def plant(duty, size, site=REF, *, added_work=0., yield_gain=0., gate=None):
    """Wet feed to liquid product. Time, yield and outside work stay separate."""
    s = site
    pos(duty)
    unit(duty, s.fraction+yield_gain)
    nonneg(size, added_work, yield_gain)
    require(yield_gain == 0 or added_work > 0, "state the cost of the hypothesis")
    # Average capacity rate is fixed. During pumping, rate rises by 1/duty.
    ntu = s.transfer*size*duty**(1-s.exponent)
    # Temperature ratio 2:1, expressed in multiples of the cold absolute inlet.
    matched, active, sensing = s.overlap, 1., 0.
    if gate is not None:
        miss, false_on, sensing = gate
        unit(miss, false_on)
        pos(sensing)
        matched = s.overlap*(1-miss)
        active = matched+(1-s.overlap)*false_on
    x = exchange(s.span, ntu, 1., 2., s.gap, matched)
    process_heat = (s.span+s.hold-x["recovered"])/s.heater
    utilities = dict(heater=process_heat, collection=s.collection, separation=s.separation,
                     treatment=s.treatment, circulation=(s.friction+s.drag*size*active)/duty,
                     sensing=sensing,
                     auxiliaries=s.overhead*duty, additional=added_work)
    bought = fsum(utilities.values())
    fraction = s.fraction+yield_gain
    waste = dict(nonproduct_feed=s.feed*(1-fraction), hot_return=x["drain"],
                 jacket_loss=s.hold, heater_loss=process_heat*(1-s.heater),
                 other_dissipation=fsum(v for k,v in utilities.items() if k!="heater"))
    return ledger("MJ/kg dry", {"feed": s.feed, **utilities}, s.feed*fraction, waste,
                  purchased=bought, duty=duty, size=size, ntu=ntu, matched=matched, active=active, **x)


def bought(result):
    return result["measures"]["purchased"]


def optimize(site=REF):
    """Exhaustive, bounded search. Do not cherry-pick the starting setting."""
    d0, n0 = BASE
    start = plant(*BASE,site)
    alone_d = min((plant(d,n0,site) for d in DUTIES), key=bought)
    alone_n = min((plant(d0,n,site) for n in SIZES), key=bought)
    # Two teams optimize independently, both assuming the other stays put.
    independent = plant(alone_d["measures"]["duty"],alone_n["measures"]["size"],site)
    both = min((plant(d,n,site) for d in DUTIES for n in SIZES), key=bought)
    return dict(current=start, time_only=alone_d, size_only=alone_n,
                isolated_choices=independent, joint=both)


def channel(low=40., high=60., noise=7., sender=.2, receiver=.3):
    """Timing example. Two one-second slots. Fixed total light/wave energy."""
    pos(low, high-low, sender, receiver)
    nonneg(noise)
    # Extra sender and receiver power is paid externally for the two seconds.
    return ledger("J per pair", dict(waves=low+high, coding=2*sender, reading=2*receiver),
                  .75*(low+high), dict(line_loss=.25*(low+high), electronics=2*(sender+receiver)),
                  worst_margin=.75*(high-low)-2*noise, peak_increase=high/((low+high)/2)-1)
