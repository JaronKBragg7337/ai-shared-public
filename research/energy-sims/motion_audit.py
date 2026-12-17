"""Alternative calculations with no simulator imports. Simulation result, not proven physically."""
from math import isclose
from itertools import product


def same(a,b):
    if not isclose(a,b,abs_tol=1e-10,rel_tol=1e-10):
        raise AssertionError((a,b))


def verify(start,row,gain,work,heat,fee,p):
    # Look from the supply meters upstream. Direct input has already displaced heat.
    x = start["inputs"]
    buy0 = sum(x.values())-x["feed"]
    eta = 1-start["other_outputs"]["heater_loss"]/x["heater"]
    effective = work-min(work*heat/eta,x["heater"])+fee
    new_raw = start["useful"]+gain
    expected = buy0+effective+p.constant+p.refining*new_raw
    same(row["total_in"],expected+x["feed"])
    same(row["useful"],p.share*new_raw)
    same(row["measures"]["purchased"],expected)
    same(row["inputs"]["heater"]*eta+row["measures"]["displaced_heat"],x["heater"]*eta)


def enumerate_indications(response,p):
    """Sum over lag, two true tie-breaks and two wrong-reading possibilities."""
    gain = 0.
    for delay,ta,tb,ea,eb in product((0,1),repeat=5):
        def preferred(row,tie):
            return tie if row[0]==row[1] else int(row[1]>row[0])
        i = preferred(response[0],ta)
        j = preferred(response[1],tb) if not delay else i
        chance = .25*(p.lag if delay else 1-p.lag)
        for bad in (ea,eb):
            chance *= p.error if bad else 1-p.error
        gain += chance*(response[0][i^ea]+response[1][j^eb])/2
    return gain*p.strength


def fixed_input_ratio(amount, input0, fuel0, input1, fuel1):
    """Sign of the gain using cross-products, without a scaled plant."""
    same((amount-fuel0)*input1, fuel1*input0-fuel0*input1)


def race_fraction(t):
    # Set relaxation rate to one. Integrate the probability that action occurs
    # with the excitation intact, in units of the combined decay time.
    from math import exp
    n = 4800
    dx = 36/n
    total_rate = 1+1/t
    total = 0.
    for i in range(n+1):
        weight = 1 if i in (0,n) else (4 if i%2 else 2)
        total += weight*exp(-i*dx)/(total_rate*t)
    return total*dx/3


def restored(delta_heat,eta,delta_pressure,intervention):
    return delta_heat/eta+delta_pressure-intervention
