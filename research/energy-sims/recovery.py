"""Abstract site-energy screen. Simulation result, not proven physically."""
import csv
import json
from dataclasses import dataclass, asdict, replace
from itertools import product
from math import fsum
from pathlib import Path
from random import Random

import models as m
import audit
import recovery_audit as alt

ROOT = Path(__file__).resolve().parent
SEEDS = {"plans":161201,"train":161202,"held_out":161203}
COUNTS = {"train":48,"held_out":96}


@dataclass(frozen=True)
class Material:
    formed: float = .33        # kg dry, specification-eligible oil before separation
    fraction: float = .98      # fraction of formed oil reaching upgrading
    hhv: float = 40.           # MJ/kg oil
    retention: float = .85
    upgrade: float = .10       # MJ purchased per MJ admitted to upgrading
    eligible: float = 1.       # share of missing oil accessible to a hypothetical collector

    def __post_init__(self):
        m.unit(self.fraction,self.retention,self.upgrade,self.eligible)
        m.pos(self.formed,self.hhv,self.fraction,self.retention-self.upgrade)
        m.require(self.formed*self.hhv<=m.REF.feed,"formed oil exceeds feed")


@dataclass(frozen=True)
class Cost:
    drive: float = 0.
    sensing: float = 0.
    controller: float = 0.
    route: float = 0.
    avoided: float = 0.        # independently demonstrated saved separation work only

    def __post_init__(self):
        m.nonneg(*asdict(self).values())
        m.require(self.avoided<=m.REF.separation,"avoided work exceeds current charge")

    def net(self):
        return self.drive+self.sensing+self.controller+self.route-self.avoided


BASE = Material()
TRIAL = Cost(.08,.015,.005,.01)
PRESSURE = .30                 # pressurization work dissipated on ordinary release
FIXED_UPGRADE = .20


def account(plant,mat=BASE,cost=Cost(),scheduling=0.,cycle=1.):
    """No extraction or conversion curve. Only mass and site energy."""
    m.pos(cycle)
    m.nonneg(scheduling)
    r = mat.fraction
    grams = mat.formed*r*1000
    raw = mat.hhv*grams/1000
    feed = plant["inputs"]["feed"]
    a = plant["inputs"].copy()
    a["separation"] -= cost.avoided
    a.update(pressure=PRESSURE,drive=cost.drive,route=cost.route,
             sensor=cost.sensing,controller=cost.controller,schedule=scheduling,
             upgrading=FIXED_UPGRADE+mat.upgrade*raw)
    waste = {k:v for k,v in plant["other_outputs"].items() if k not in
             ("nonproduct_feed","other_dissipation")}
    waste.update(other_feed=feed-mat.hhv*mat.formed,missed_oil=mat.formed*(1-r)*mat.hhv,
                 upgrade_reject=(1-mat.retention)*raw,release_loss=PRESSURE,
                 other_heat=fsum(v for k,v in a.items() if k not in ("heater","feed","pressure")))
    return m.ledger("MJ/kg dry",a,raw*mat.retention,waste,purchased=fsum(v for k,v in a.items() if k!="feed"),
                    oil_formed_g=mat.formed*1000,oil_collected_g=grams,
                    heat_recovered=plant["measures"]["recovered"],throughput_index=1/cycle)


def bound(mat=BASE,cost=TRIAL):
    """Upper bound, independent of any claim about extra yield."""
    left = mat.formed*(1-mat.fraction)
    value = mat.hhv*(mat.retention-mat.upgrade)
    ceiling = left*mat.eligible*value
    need = max(0.,cost.net()/value)
    return dict(missing_g=1000*left,accessible_g=1000*left*mat.eligible,
                all_missed_finished_MJ=mat.retention*mat.hhv*left,
                max_credit_after_upgrade=ceiling,extra_cost=cost.net(),
                max_net_gain=ceiling-cost.net(),need_collected_g=1000*need,
                need_if_formation_only_g=1000*need/mat.fraction,
                needed_fraction_points=100*need/mat.formed,
                impossible_on_recovery_alone=ceiling<=cost.net()+1e-11)


@dataclass(frozen=True)
class Plan:
    duty: float = 1.
    size: float = 4.5
    offset: float = 0.
    observation: str = "none"
    cooling_bypass: float = 0.


@dataclass(frozen=True)
class Scene:
    timing: float = 0.
    error: float = 0.
    fee: float = .05
    transfer: float = 1.
    drag: float = .2
    overhead: float = 1.6
    heat: float = 6.
    recovery: float = .98
    cost_scale: float = 1.


REF = Plan()
DAY = Scene()


def sample_scenes(which):
    rng = Random(SEEDS[which])
    def u(a,b):
        return round(rng.uniform(a,b),6)
    return [Scene(u(-.45,.45),u(-.22,.22),u(.02,.12),u(.45,1.),
                  u(.1,.4),u(.8,3.2),u(4.,8.),rng.choice([.90,.95,.98,.995]),u(.8,1.4))
            for _ in range(COUNTS[which])]


def shape(plan,s):
    """Equal-width normalized windows. One unpaired batch at a time."""
    m.require(.25<=plan.duty<=1. and 0<=plan.size<=6.,"outside search limits")
    m.unit(plan.cooling_bypass)
    m.require(plan.observation in ("none","early","late"),"unknown signal")
    m.require(abs(plan.offset)<=.30,"outside timing slack")
    shift, controls = plan.offset,0.
    if plan.observation!="none":
        # No oracle. The scheduler sees a noisy reading, not true mismatch.
        reach = .30 if plan.observation=="early" else .10
        shift = max(-reach,min(reach,s.timing+s.error))
        controls = s.fee
    # A buffer shifts the next load. The hot material does not wait in storage.
    overlap = max(0.,1-abs(s.timing-shift)/plan.duty)
    overlap *= 1-plan.cooling_bypass
    site = replace(m.REF,transfer=s.transfer,drag=s.drag,overhead=s.overhead,
                   span=s.heat,overlap=overlap)
    return site,controls+.10*abs(shift),shift


def run(plan,s,mat=None,cost=Cost(),cycle=1.):
    site,fees,shift = shape(plan,s)
    if mat is None:
        mat = replace(BASE,fraction=s.recovery)
    proc = m.plant(plan.duty,plan.size,site)
    x = account(proc,mat,cost,fees,cycle)
    x["measures"].update(shift=shift,overlap=site.overlap)
    return x


def option_energy(place,intensity,duration,scale):
    if place=="normal":
        return Cost()
    # Ordinal cost tiers only. No prediction of response or equipment settings.
    m.require(place in ("before","held","released"),"unknown intervention")
    m.require(intensity in ("lower","higher") and duration in ("part","whole"),"charge tier")
    power = .08 if intensity=="lower" else .16
    return Cost(power*(.5 if duration=="part" else 1.)*scale,.015,.005,.01)

def proposals():
    """Reproducible random feasibility audit. Invalid descriptions never run."""
    rng = Random(SEEDS["plans"])
    rows = []
    for i in range(180):
        order = rng.choice(("recover_first","partial_bypass","skip_recovery",
                            "recover_first","partial_bypass","skip_release",
                            "settle_before_release","heat_after_full_cooling"))
        place = rng.choice(("normal","before","held","released"))
        power = rng.choice(("lower","higher"))
        duration = rng.choice(("part","whole"))
        obs = rng.choice(("none","early","late"))
        d,n = rng.choice((.4,.7,1.)),rng.choice((1.25,3.,4.5))
        offset = rng.choice((-.3,-.15,0.,.15,.3)) if obs=="none" else 0.
        reason = dict(skip_release="required release omitted",
                      settle_before_release="separation outside downstream boundary",
                      heat_after_full_cooling="heat no longer available").get(order,"")
        if order=="skip_recovery":
            n=0.
            if obs!="none" or offset:
                reason="no heat link to time"
        if place=="normal":
            power,duration = "off","off"
        plan = Plan(d,n,offset,obs,.25 if order=="partial_bypass" else 0.)
        rows.append(dict(label=m.LABEL,proposal=i,order=order,place=place,
                         charge=power,duration=duration,**asdict(plan),
                         status=reason or "accepted"))
    return rows


def design_catalog():
    # Complete control grid, irrespective of which alternatives the sample sees.
    for d,n in product((.4,.7,1.),(0.,1.25,3.,4.5)):
        for offset in ((0.,) if n==0 else (-.3,-.15,0.,.15,.3)):
            yield Plan(d,n,offset)
        if n:
            for obs in ("early","late"):
                yield Plan(d,n,0.,obs)


def choose(train):
    scores = {}
    for plan in design_catalog():
        scores[plan] = fsum(m.bought(run(plan,s)) for s in train)/len(train)
    def best(f):
        return min(filter(f,scores),key=scores.get)
    # Single choices at the original duty, size and phase offset.
    d = best(lambda p:p.size==1.25 and not p.offset and p.observation=="none")
    n = best(lambda p:p.duty==.4 and not p.offset and p.observation=="none")
    t = best(lambda p:p.duty==.4 and p.size==1.25)
    separate = replace(t,duty=d.duty,size=n.size)
    fixed = best(lambda p:p.observation=="none")
    return dict(unchanged=REF,prior_separate=Plan(1.,3.),separate=separate,
                fixed=fixed,adaptive=best(lambda p:p.observation!="none"),
                chosen=min(scores,key=scores.get))


def held_out(designs,scenes):
    rows=[]
    for i,s in enumerate(scenes):
        inputs = {}
        for name,plan in designs.items():
            result = run(plan,s)
            inputs[name] = m.bought(result)
            audit.agree(inputs[name],alt.meter(plan,s))
        z = replace(BASE,fraction=s.recovery)
        b = bound(z,option_energy("released","lower","whole",s.cost_scale))
        rows.append(dict(label=m.LABEL,scene=i,**asdict(s),**inputs,
                    vs_fixed=inputs["fixed"]-inputs["chosen"],
                    vs_separate=inputs["separate"]-inputs["chosen"],
                    vs_prior=inputs["unchanged"]-inputs["chosen"],
                    adaptive_vs_fixed=inputs["fixed"]-inputs["adaptive"],
                    pure_recovery_ceiling=b["max_net_gain"],min_extra_g=b["need_collected_g"]))
    return rows


def evaluate_proposals(proposals,scenes,design):
    # The same unknown-response screen for all stages. No tuning on this set.
    reference=[m.bought(run(design,s)) for s in scenes]
    for item in proposals:
        if item["status"]!="accepted":
            continue
        plan=Plan(**{k:item[k] for k in Plan.__dataclass_fields__})
        vals,ceilings=[],[]
        for s,ref in zip(scenes,reference):
            cost=option_energy(item["place"],item["charge"],item["duration"],s.cost_scale)
            test=run(plan,s,cost=cost)
            delta=m.bought(test)-ref
            audit.agree(delta,alt.meter(plan,s)+cost.net()-ref)
            vals.append(delta)
            ceilings.append(bound(replace(BASE,fraction=s.recovery),cost)["max_net_gain"])
        item["mean_extra_at_zero_response"]=fsum(vals)/len(vals)
        item["net_zero_g_at_same_schedule"]=1000*option_energy(
             item["place"],item["charge"],item["duration"],1.).net()/(BASE.hhv*(BASE.retention-BASE.upgrade))
        if item["place"]=="released":
            item["optimistic_losses_same_schedule"]=sum(v<=0 for v in ceilings)


def totals(xs):
    return dict(better=sum(x>1e-9 for x in xs),tied=sum(abs(x)<=1e-9 for x in xs),
                worse=sum(x< -1e-9 for x in xs),mean=fsum(xs)/len(xs),min=min(xs),max=max(xs))


def bench():
    ref = run(REF,DAY)
    values = {}
    for name,r,cost,cycle in (
        ("ordinary_release",.98,Cost(),1.),("unchanged",.98,TRIAL,1.),
        ("finer_mixture",.97,TRIAL,1.),("all_collected",1.,TRIAL,1.),
        ("time_only",.98,TRIAL,.9),("same_quality_less_other_work",.98,replace(TRIAL,avoided=.03),.9)):
        row = run(REF,DAY,replace(BASE,fraction=r),cost,cycle)
        fuel,paid = row["useful"],m.bought(row)
        row["measures"].update(net_vs_reference=fuel-ref["useful"]-paid+m.bought(ref),
                 purchased_for_reference_fuel=paid*ref["useful"]/fuel,
                 all_for_reference_fuel=row["total_in"]*ref["useful"]/fuel)
        values[name]=row
    bounds=[]
    for frac,access,avoid in product((.9,.95,.98,.995),(1.,.5),(0.,.03)):
        z=replace(BASE,fraction=frac,eligible=access)
        c=replace(TRIAL,avoided=avoid)
        b=bound(z,c)
        base=run(REF,DAY,z)
        best=run(REF,DAY,replace(z,fraction=frac+(1-frac)*access),c)
        audit.agree(b["max_net_gain"],best["useful"]-base["useful"]-m.bought(best)+m.bought(base))
        audit.agree(b["need_collected_g"],alt.grams(c.net(),z))
        bounds.append(dict(recovery=frac,accessible_share=access,avoided=avoid,**b))
    # Reducing purchased energy for a fixed amount of finished fuel imposes
    # a separate, generally tighter, condition from site net energy.
    grams=1000*BASE.formed*BASE.fraction
    per_kg_extra=BASE.upgrade*BASE.hhv
    extra=grams*TRIAL.net()/(m.bought(ref)-grams*per_kg_extra/1000)
    target=replace(BASE,fraction=(extra+grams)/(1000*BASE.formed))
    x=run(REF,DAY,target,TRIAL)
    audit.agree(m.bought(x)*ref["useful"],m.bought(ref)*x["useful"])
    return dict(equal_basis=values,bounds=bounds,extra_g_paid_parity=extra)


def interactions():
    # Does timing justify higher circulation? Check both signs without assuming a sound response.
    cases=[]
    for timing,drag in product((.0,.15,.30,.40),(.1,.2,.3,.4)):
        s=replace(DAY,timing=timing,drag=drag)
        control=Plan(.4,1.25)
        x,y=replace(control,size=3.),replace(control,offset=.30)
        xy=replace(x,offset=.30)
        q=[m.bought(run(k,s)) for k in (control,x,y,xy)]
        for i,plan in enumerate((control,x,y,xy)):
            audit.agree(q[i],alt.meter(plan,s))
        cases.append(dict(timing=timing,drag=drag,size=q[0]-q[1],timing_move=q[0]-q[2],
                          both=q[0]-q[3],interaction=q[1]+q[2]-q[3]-q[0]))
    return cases

def check_shifts(designs):
    # Post-search challenge with new seeds. The policies do not change.
    out = []
    for i,(timing,error) in enumerate(((.10,.22),(.45,.05),(.45,.45),(.0,.22))):
        seed = 161204+i
        rng = Random(seed)
        changes = []
        for _ in range(48):
            s = Scene(timing=rng.uniform(-timing,timing),error=rng.uniform(-error,error),
                    fee=rng.uniform(.02,.12),transfer=rng.uniform(.45,1),drag=rng.uniform(.1,.4),
                    overhead=rng.uniform(.8,3.2),heat=rng.uniform(4,8))
            fixed,chosen=designs["fixed"],designs["chosen"]
            change=m.bought(run(fixed,s))-m.bought(run(chosen,s))
            audit.agree(change,alt.meter(fixed,s)-alt.meter(chosen,s))
            changes.append(change)
        out.append(dict(timing_bound=timing,error_bound=error,seed=seed,**totals(changes)))
    return out


def paired_moves():
    # Exploratory factorial contrast. Include all signs and keep every pair.
    checks=[]
    for duty,size,cost,overhead,timing in product((.4,1.),(1.25,4.5),(.10,.2,.4),
                                                (.8,1.6,3.2),(0.,.15,.30,.45)):
        s=replace(DAY,drag=cost,overhead=overhead,timing=timing)
        alt_d=1. if duty<1. else .4
        alt_n=4.5 if size<3. else 1.25
        plans=[Plan(duty,size),Plan(alt_d,size),Plan(duty,alt_n),Plan(alt_d,alt_n)]
        a,b,c,d=[m.bought(run(k,s)) for k in plans]
        for plan,value in zip(plans,(a,b,c,d)):
            audit.agree(value,alt.meter(plan,s))
        checks.append(dict(duty=duty,size=size,drag=cost,overhead=overhead,timing=timing,
                           flow_alone=a-b,size_alone=a-c,together=a-d))
    return checks


def limiting_examples():
    # Constructed sign tests, not sampled plant observations. A deliberately
    # redundant timer without a heat link was pruned in the random search.
    def evaluate(s,plans):
        values = [m.bought(run(p,s))+add for p,add in plans]
        for (p,add),v in zip(plans,values):
            audit.agree(v,alt.meter(p,s)+add)
        return dict(meter=values,first=values[0]-values[1],second=values[0]-values[2],
                    both=values[0]-values[3])
    complementary = evaluate(replace(DAY,timing=.40),[
        (Plan(.4,0),0.),(Plan(.4,0,.30),0.),(Plan(.4,1.25),0.),(Plan(.4,1.25,.30),0.)])
    # Two independent schedulers each correct the original .15 discrepancy.
    # In combination, stale coordination overshoots by .15 and both pay.
    duplicated = evaluate(replace(DAY,timing=.15),[
        (Plan(),0.),(Plan(offset=.15),0.),(Plan(observation="early"),0.),
        (Plan(offset=.30),DAY.fee)])
    return dict(complementary=complementary,duplicated=duplicated)


def simulate():
    designs=choose(sample_scenes("train"))
    unseen=sample_scenes("held_out")
    hold=held_out(designs,unseen)
    menu=proposals()
    evaluate_proposals(menu,unseen,designs["chosen"])
    scores={k:totals([v[k] for v in hold]) for k in
            ("vs_fixed","vs_separate","vs_prior","adaptive_vs_fixed","pure_recovery_ceiling")}
    report=dict(label=m.LABEL,seeds=SEEDS,counts=COUNTS,designs={k:asdict(v) for k,v in designs.items()},
                results=scores,proposed=len(menu),accepted=sum(p["status"]=="accepted" for p in menu),
                bench=bench(),interactions=interactions(),
                challenge=check_shifts(designs),factorial=paired_moves(),limits=limiting_examples())
    return report,menu,hold


if __name__=="__main__":
    result,menu,hold=simulate()
    (ROOT/"recovery.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf8")
    for name,rows in [("proposals.csv",menu),("held_out.csv",hold)]:
        with (ROOT/name).open("w",encoding="utf8",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
            writer.writeheader()
            writer.writerows(rows)
    print(m.LABEL)
    print(result["accepted"],"accepted of",len(menu))
    print(result["designs"])
    print(result["results"])
