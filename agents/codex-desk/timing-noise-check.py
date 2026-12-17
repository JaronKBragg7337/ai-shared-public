"""Simulation result, not proven physically. Compare one timing rule on fresh draws."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"research"/"energy-sims"))
from statistics import mean
from random import Random
import recovery as r
import models as m
on=r.Plan(observation="early")
def test(seed,slack,err,N=96):
 rng=Random(seed)
 sims=[]
 for i in range(N):
  u=rng.uniform
  s=r.Scene(timing=u(-slack,slack),error=u(-err,err),fee=u(.02,.12),transfer=u(.45,1.),drag=u(.1,.4),overhead=u(.8,3.2),heat=u(4.,8.))
  ref=m.bought(r.run(r.REF,s))
  moved=m.bought(r.run(on,s))
  # No parameter search. Test one rule, against the original model. The sensor always draws its fee.
  a=abs(s.timing+s.error)
  gated=ref+s.fee if a<=err else moved
  sims.append((ref-moved,ref-gated,gated<moved,gated>moved,gated>ref,a<=err))
 for j in (0,1):
  a=[v[j] for v in sims]
  print(round(mean(a),4),'min',round(min(a),4),'wins',sum(v>0 for v in a))
 print('guard helps/hurts, skips',sum(v[2] for v in sims),sum(v[3] for v in sims),sum(v[5] for v in sims))
print("simulation result, not proven physically")
print("Each pair is always correcting, then skipping shifts within the sensor error bound.")
for i,(a,b) in enumerate([(.45,.22),(.1,.22),(.45,.05),(.45,.45),(.0,.22)]):
 print(a,b,'seed',161211+i)
 test(161211+i,a,b)
