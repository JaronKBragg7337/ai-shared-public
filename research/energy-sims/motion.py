"""Private energy comparison. Simulation result, not proven physically.

A and B are dimensionless alternatives. Nothing here predicts chemical response.
"""
from dataclasses import dataclass, asdict, replace
from itertools import product
from pathlib import Path
import csv
import json
import models as m
import motion_audit as check

ROOT = Path(__file__).resolve().parent
JOINT = (1.,4.5)
SEPARATE = (1.,3.)


@dataclass(frozen=True)
class Assumptions:
    share: float = .85          # crude energy surviving to a common finished specification
    refining: float = .10       # purchased upgrading MJ per MJ of crude
    constant: float = .20       # other refining MJ per kg dry
    heat: float = .45           # fraction of drive electricity that replaces process heat
    error: float = .10          # wrong indication
    lag: float = .25            # chance second indication comes from first interval
    staged: float = .02         # timing/switch fee
    feedback: float = .075      # all sensing, logic and switching
    strength: float = 1.        # hypothetical extra raw MJ/kg if aligned throughout

    def __post_init__(self):
        m.unit(self.share,self.heat,self.error,self.lag)
        m.pos(self.share,self.staged,self.feedback)
        m.nonneg(self.refining,self.constant,self.strength)


REF = Assumptions()
# Rows are intervals, columns anonymous alternatives. The hypotheses are paired
# with their reversals and with no-selectivity controls, never fitted to algae.
CASES = {
    "heat_only": ((0.,0.),(0.,0.)),
    "mixing_only": ((.6,.6),(.6,.6)),
    "harm": ((-.2,-.2),(-.2,-.2)),
    "fixed_A": ((1.,0.),(1.,0.)),
    "fixed_B": ((0.,1.),(0.,1.)),
    "A_then_B": ((1.,0.),(0.,1.)),
    "B_then_A": ((0.,1.),(1.,0.)),
    "early_only": ((1.,0.),(0.,0.)),
    "late_only": ((0.,0.),(0.,1.))
}
POLICIES = ("plain","heater","mix","mix_equal","AA","BB","AB","BA",
            "A_off","B_off","off_A","off_B","feedback")


def policy(case,name,p=REF):
    """Return raw energy change, wall input, usable-heat share and overhead."""
    m.require(case in CASES and name in POLICIES,"unknown comparison")
    a,b = CASES[case]
    if name=="plain":
        return 0.,0.,0.,0.
    if name=="heater":
        return 0.,1.,.9,0.
    if name in ("mix","mix_equal"):
        gain = p.strength*.6 if case=="mixing_only" else 0.
        return gain,(.4 if name=="mix" else 1.),p.heat,0.
    if name=="feedback":
        # The indication may lag. On a flat interval neither action is better.
        def prob_A(row):
            return 1-p.error if row[0]>row[1] else p.error if row[0]<row[1] else .5
        first = prob_A(a)
        second = p.lag*first+(1-p.lag)*prob_A(b)
        gain = first*a[0]+(1-first)*a[1]+second*b[0]+(1-second)*b[1]
        return p.strength*gain/2,1.,p.heat,p.feedback
    choices = name.split("_") if "_" in name else list(name)
    gain = sum(row[0 if c=="A" else 1] for row,c in zip((a,b),choices) if c!="off")
    return p.strength*gain/2, (0.5 if "off" in choices else 1.),p.heat, (0 if name in ("AA","BB") else p.staged)


def account(start,gain,work,heat,fee,p=REF,product_share=None,upgrade_extra=0.):
    """Dry-feed basis. Equal heat duty. Credit displaced heater input once."""
    m.nonneg(work,fee,upgrade_extra)
    if product_share is None:
        product_share = p.share
    m.unit(heat,product_share)
    m.pos(product_share)
    feed = start["inputs"]["feed"]
    oil = start["useful"]+gain
    m.pos(oil)
    m.require(oil<=feed,"crude energy exceeds the feed")
    h = start["inputs"]["heater"]
    # Infer actual efficiency from the original heater loss, independent of drive.
    eta = 1-start["other_outputs"]["heater_loss"]/h
    delivered = h*eta
    replaced = min(delivered,work*heat)
    heater = max(0.,(delivered-replaced)/eta)
    upgrade = p.constant+p.refining*oil+upgrade_extra
    charges = {k:v for k,v in start["inputs"].items() if k not in ("feed","heater")}
    supply = dict(feed=feed,heater=heater,**charges,drive=work,measurement=fee,refining=upgrade)
    losses = dict(unconverted=feed-oil,upgrade_reject=oil*(1-product_share),
                  upgrade_input=upgrade,control=fee,unused_drive=work-replaced,
                  process_heat=delivered,heater_loss=heater*(1-eta),other_utilities=sum(charges.values()))
    return m.ledger("MJ/kg dry",supply,oil*product_share,losses,raw=oil,
                    purchased=sum(v for k,v in supply.items() if k!="feed"),
                    returned=start["measures"]["recovered"],displaced_heat=replaced,
                    useful_heat=delivered)


def compare(row,reference):
    """Use each original budget on its own, then impose both caps together."""
    f,fr = row["useful"],reference["useful"]
    a,b = row["total_in"],reference["total_in"]
    p,q = m.bought(row),m.bought(reference)
    amount = fr/f
    return dict(fuel_at_total_budget=f*b/a, fuel_at_purchase_budget=f*q/p,
                fuel_under_both_caps=f*min(b/a,q/p), fuel_same_feed=f,
                paid_for_same_fuel=p*amount, total_for_same_fuel=a*amount,
                net_change_same_feed=(f-p)-(fr-q))


def evaluate(start,case,name,p=REF):
    gain,work,heat,fee = policy(case,name,p)
    row = account(start,gain,work,heat,fee,p)
    check.verify(start, row, gain,work,heat,fee,p)
    # Two identical target heat loads. The normal heater backs off in each
    # interval. These are bookkeeping constraints, not measured temperatures.
    w1,w2 = (work,0.) if name.endswith("_off") else (0.,work) if name.startswith("off_") else (work/2,work/2)
    target = row["measures"]["useful_heat"]/2
    eta = 1-start["other_outputs"]["heater_loss"]/start["inputs"]["heater"]
    demand = [(target-heat*w)/eta for w in (w1,w2)]
    m.nonneg(*demand)
    check.same(sum(demand),row["inputs"]["heater"])
    row["intervals"] = [dict(drive=w,heater=h,heat=w*heat+h*eta) for w,h in zip((w1,w2),demand)]
    if name=="feedback":
        check.same(gain, check.enumerate_indications(CASES[case],p))
    return row


def gains_needed(start,reference,p,fee,work=1.):
    h = start["inputs"]["heater"]
    delta = work+fee-min(h,work*p.heat/.9)
    raw = start["useful"]
    results = {}
    for kind,base,cap in (("net",0.,0.), ("paid",m.bought(start),m.bought(reference)),
                          ("total",start["total_in"],reference["total_in"])):
        if kind=="net":
            cost = delta+m.bought(start)+p.constant+p.refining*raw-m.bought(reference)
            slope = p.share-p.refining
        else:
            cost = base+delta+p.constant+p.refining*raw-cap
            slope = cap/raw-p.refining
        if slope<=0 or cost/slope>start["inputs"]["feed"]-raw:
            results[kind] = None
            continue
        root = cost/slope
        trial = account(start,root,work,p.heat,fee,p)
        c = compare(trial,reference)
        check.same(c["net_change_same_feed"] if kind=="net" else
                   c[kind+"_for_same_fuel"]-cap,0.)
        results[kind] = root
    return results

def main_cases(start,sep):
    joint = evaluate(start,"heat_only","plain")
    benchmark = evaluate(sep,"heat_only","plain")
    cases = {}
    for case in CASES:
        alternatives = {}
        for name in POLICIES:
            trial = evaluate(start,case,name)
            c = compare(trial,joint)
            check.fixed_input_ratio(c["fuel_at_total_budget"],joint["total_in"],joint["useful"],
                                    trial["total_in"],trial["useful"])
            check.fixed_input_ratio(c["fuel_at_purchase_budget"],m.bought(joint),joint["useful"],
                                    m.bought(trial),trial["useful"])
            alternatives[name] = dict(ledger=trial,vs_joint=c,vs_separate=compare(trial,benchmark))
        cases[case] = alternatives
    need = {}
    for k,fee in [("fixed",0.),("staged",REF.staged),("feedback",REF.feedback)]:
        need[k] = dict(vs_joint=gains_needed(start,joint,REF,fee),
                       vs_separate=gains_needed(start,benchmark,REF,fee))
    return dict(cases=cases,required_extra_raw=need,joint=joint,separate=benchmark)


def prior_variations(start):
    """Compare identical assumed responses at different output quality and heat credit."""
    time_series = {}
    for case in ("fixed_A","A_then_B"):
        time_series[case] = []
        for error,lag in product((0.,.1,.25,.5), (0.,.25,.5,1.)):
            p = replace(REF,error=error,lag=lag)
            row = evaluate(start,case,"feedback",p)
            ref = evaluate(start,case,"plain",p)
            time_series[case].append(dict(error=error, lag=lag, **compare(row,ref)))
    quality = []
    for q,extra,heat in product((.75,.80,.85), (0.,.30), (0.,.45,.90)):
        p = replace(REF,heat=heat)
        trial = account(start,*policy("A_then_B","feedback",p),p,
                        product_share=q,upgrade_extra=extra)
        base = evaluate(start,"heat_only","plain",p)
        comp = compare(trial,base)
        check.same(comp["net_change_same_feed"],
                   14*q-13.2*.85-1.-p.feedback+heat/.9-.08-extra)
        quality.append(dict(share=q,extra=extra,heat=heat,**comp))
    return dict(information=time_series,quality=quality)


def grid():
    """This grid is a list of stressors. None represents a named species."""
    columns = ("heat_only","mixing_only","harm","fixed_A","fixed_B",
               "A_then_B","B_then_A","early_only","late_only")
    for profile,energy,share in (("low",17.,.45),("middle",22.,.60),("high",26.,.70)):
        start = m.plant(*JOINT,replace(m.REF,feed=energy,fraction=share))
        for case,heat,strength,err,lag in product(columns,(0.,.45,.90),(.2,.8,1.5),
                                                 (0.,.1,.25,.5),(0.,.25,1.)):
            p = replace(REF,heat=heat,strength=strength,error=err,lag=lag)
            ref = evaluate(start,case,"plain",p)
            row = dict(label=m.LABEL,profile=profile,feed=energy,crude_share=share,
                       response=case,heat_credit_fraction=heat,strength=strength,
                       wrong=err,late=lag)
            for name in ("AA","BB","AB","BA","mix","feedback"):
                candidate = evaluate(start,case,name,p)
                delta = compare(candidate,ref)
                row[name+"_net"] = delta["net_change_same_feed"]
                if name=="feedback":
                    row["feedback_paid_saved"] = m.bought(ref)-delta["paid_for_same_fuel"]
                    row["feedback_fuel_under_both_caps_change"] = delta["fuel_under_both_caps"]-ref["useful"]
                    row["feedback_total_saved"] = ref["total_in"]-delta["total_for_same_fuel"]
            row["feedback_minus_best_fixed"] = row["feedback_net"]-max(row["AA_net"],row["BB_net"])
            row["feedback_minus_best_simple"] = row["feedback_net"]-max(0.,row["AA_net"],row["BB_net"],row["mix_net"])
            yield row


def summarize(rows):
    def tally(values):
        return dict(better=sum(x>1e-9 for x in values),tie=sum(abs(x)<=1e-9 for x in values),
                    worse=sum(x< -1e-9 for x in values),smallest=min(values),largest=max(values))
    return {key:tally([r[key] for r in rows]) for key in rows[0] if key.startswith("feedback_")}


def pathway_limits(start):
    """Sensitivity bounds, not substance-specific predictions, rates or settings."""
    ref = evaluate(start,"heat_only","plain")
    rows = []
    def record(kind,extra,**scenario):
        out = account(start,extra,1.,REF.heat,0.)
        c = compare(out,ref)
        check.same(c["net_change_same_feed"],(REF.share-REF.refining)*extra-.50)
        rows.append(dict(origin=kind,raw_gain=extra,**scenario,**c))
    for common,specific in product((0.,.60),(0.,.25,.75)):
        # Credit common effects to the cheaper mixing control as well.
        control = account(start,common,.4,REF.heat,0.)
        record("acoustic",common+specific, common_effect=common,
               distinct_effect=specific, mix_gain=compare(control,ref)["net_change_same_feed"],
               extra_over_mix=(REF.share-REF.refining)*specific-.30)
        check.same(rows[-1]["net_change_same_feed"]-rows[-1]["mix_gain"],
                   rows[-1]["extra_over_mix"])
    for coupling,ratio in product((.25,.5,1.),(.01,.1,1.,10.,100.)):
        # Conditional thought experiment. Two independent exponential clocks.
        # Test a 1 MJ/kg ceiling on extra chemical energy retained from FEED.
        remaining = 1./(1.+ratio)
        check.same(remaining,check.race_fraction(ratio))
        record("infrared",coupling*remaining,coupling=coupling,
               action_time_over_relaxation_time=ratio,retained=remaining)
    return rows


def maintenance():
    """Compare incremental help AFTER ordinary maintenance, conditional on response."""
    rows = []
    # Severity z=0 clean, z=1 impaired. Ordinary care leaves 0.40 severity.
    def at(z):
        return m.plant(*JOINT,replace(m.REF,transfer=1-.55*z,drag=.20*(1+z)))
    standard = at(.40)
    routine = .12
    original = m.bought(standard)+routine
    for name,cost in (("signal",.03),("intermittent",.18)):
        def difference(z):
            return original-(m.bought(at(z))+routine+cost)
        lo,hi=0.,.4
        m.require(difference(lo)>0 and difference(hi)<0,"no threshold in range")
        for _ in range(48):
            mid=(lo+hi)/2
            if difference(mid)>0:
                lo=mid
            else:
                hi=mid
        for z in (.40,.35,.25,.45):
            candidate = at(z)
            gain = difference(z)
            dh = candidate["measures"]["recovered"]-standard["measures"]["recovered"]
            dc = standard["inputs"]["circulation"]-candidate["inputs"]["circulation"]
            check.same(gain,check.restored(dh,.9,dc,cost))
            rows.append(dict(kind=name,additional=cost,ordinary=original,remaining=z,
                             paid=original-gain,heat_restored=dh,less_pumping=dc,
                             saved=gain,break_even_severity=(lo+hi)/2))
    return rows


def report():
    opt = m.optimize()
    m.require(all(tuple(opt[k]["measures"][i] for i in ("duty","size"))==target for k,target in
                  [("joint",JOINT),("isolated_choices",SEPARATE)]),"prior design changed")
    start = opt["joint"]
    comparison = main_cases(start,opt["isolated_choices"])
    rows = list(grid())
    result = dict(label=m.LABEL, assumptions=asdict(REF), responses=CASES,
                  comparison=comparison, variations=prior_variations(start),
                  pathways=pathway_limits(start), maintenance=maintenance(), stress=summarize(rows))
    return result,rows


if __name__=="__main__":
    result,rows = report()
    (ROOT/"motion_results.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf8")
    with (ROOT/"motion_cases.csv").open("w",encoding="utf8",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(m.LABEL,len(rows),"sensitivity cases")
    print(result["comparison"]["required_extra_raw"])
    print(result["stress"])
