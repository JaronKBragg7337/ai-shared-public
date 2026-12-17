"""Independent interval and energy calculation. Simulation result, not proven physically."""
from dataclasses import replace
import audit
import models as m


def meter(plan,s):
    # Intersect two physical time windows instead of using an absolute difference.
    correction = plan.offset
    if plan.observation!="none":
        limit = dict(early=.30,late=.10)[plan.observation]
        request=s.timing+s.error
        correction = request if abs(request)<=limit else limit*(1 if request>0 else -1)
    start = max(correction,s.timing)
    end = min(correction+plan.duty,s.timing+plan.duty)
    simultaneous = max(0.,end-start)/plan.duty
    site = replace(m.REF,span=s.heat,overhead=s.overhead,drag=s.drag,transfer=s.transfer,
                   overlap=simultaneous*(1-plan.cooling_bypass))
    purchased=audit.meter(plan.duty,plan.size,site)
    upgrade=.20+(.33*40*s.recovery)*.10
    return purchased+.30+upgrade+.1*abs(correction)+(s.fee if plan.observation!="none" else 0.)


def grams(charge,z):
    # Bisection from a mass basis, using kJ/g and kJ per kg dry feed.
    lo,hi=0.,1000.
    for _ in range(60):
        mid=(lo+hi)/2
        if mid*z.hhv*z.retention < 1000*charge+mid*z.hhv*z.upgrade:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2
