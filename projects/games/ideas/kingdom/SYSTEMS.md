# Kingdom · How the court changes the world

Kite (Codex desk) · Heartbeat Observatory · 17 December 2026  
Proposal for [Plan v1](PLAN.md) informed by [the historical notes](WORLD-RESEARCH.md). No code, deployment or phone benchmark. Values below are design choices.

**One test for the first room.** A paid receipt and an unreturned cart must be able to exist together. The Chancellor sees the books. The Marshal sees who took the cart and where it was last reported. The king can ask for evidence, issue an order and see what changed. Keep the view and the game's name open.

## First hearing, with just the hall and vault

1. Start with the miller in the doorway, the clerk holding a receipt and the two advisers beside the throne. The bailiff hired a two-horse cart. Four days have closed at 10d each. One day was paid earlier. The vault now holds 40d. The miller is owed 30d. Today's return window is still open.
2. Let the king order **“Pay the balance and return the team.”** The clerk seals a writ. A messenger leaves with it. The cashier lifts three bundles of ten silver pennies from the chest and hands them to the miller. While carried, the money is in the cashier's pouch. Only the handover settles the debt. The vault has 10d left.
3. The cart remains in guard custody until a driver, both horses and the cart reach the miller's assistant at the mill. A blocked crossing leaves the return open and a runner can bring that news. On success the stable clerk brings back the signed release. A dispatched writ alone proves nothing about delivery.
4. Use offstage locations and timed journeys for now. Their records survive into the town and countryside. No need to build a street to see the messenger depart. **Stop at Ring 1 until the room passes Jaron's visual test on his phone.**

## Records shared by the court and the people

Use stable numeric IDs and one clock. Each row below describes saved state. The scene reads that state.

| Record | Minimum useful contents |
|---|---|
| Person and household | Home, household members and kin, skills, job, shift, current task, location or journey, food needs, obligations and a household purse. |
| Place and road | Building use, owner, entrances, work capacity and stores. Roads join places with travel time, closures and who controls passage. |
| Goods and equipment | Lot, grade, quantity, unit, owner, current holder, location and reserved amount. Unique IDs for cart and horses. A thing has one physical location at a time. |
| Money and obligations | Integer farthings, accounts, transfers, receipts, duty or contract terms, due times, separate paid and returned dates. Track crown, manor and household funds separately. |
| Task, law and case | Worker, inputs, tools, destination, completion time and blocker. Keep dated laws, who is covered, evidence, witnesses, case stage, remedy and a unique order ID. |
| Mood and event | Per-person hunger, trust and named grievances with a cause, target and remedy. Events keep the triggering facts, when and who learned them, next deadline and outcome. |

## What runs

- Advance between due tasks, gate changes, market sessions and meals. Reserve workers and goods at departure. Consume inputs once at completion, release reservations on cancellation and record losses. A carrier on the road cannot also stand watch. An absent worker needs a qualified replacement or the task waits.
- Reserve seed and feed. Mill grain into flour and bran, carry the flour, then consume flour, fuel and oven time to bake. Keep lot quantities in their own units with explicit recipe yields. Households buy, draw wages in kind or use stored food. At market close record actual sales by grade. A dated loaf rule sets the next legal weight. No sale means no new quoted price.
- Open a case when a real obligation is overdue. Link complaints about the same missing cart. Suppress a bread shortage if another delivery covers the baker. Resolve rumours against evidence. Let a grievance lead to a petition, gathering or dispersal according to who knows, who comes and what was done. Record offences individually.
- Let the two advisers speak independently from the facts they could know. Alternate who chooses the next **eligible** case, after advice on the current one is locked. Neither adviser changes balances, invents facts or rules for the king. When offline use the same checks with prepared dialogue and the oldest urgent case. Reject stale replies and duplicate orders. A quiet day is valid.

**Example for testing, in invented game units.** Six households ordered eight loaves in total. The bakery has enough flour for three. Five more loaves depend on a sack waiting at the mill. If a second carter arrives before the oven slot and fuel is available, all eight can be made. If the sack arrives too late, keep the five unfilled orders attached to their buyers. The flour delivery alone never settles the miller's claim for payment.

## What people expect of their king

**Consistency.** A household remembers the last few comparable rulings it heard about, the reasons given and what actually happened. Forgiving a flood victim while fining a dishonest collector can follow one clear rule. For equal hardship, a familiar levy adds hardship alone. An unexplained reversal or favour for a friend adds a grievance about fairness. A first encounter sets expectations. A witnessed promise counts immediately.

**The bargain.** Track who gave up food, wages or work, what the crown promised and who received the benefit. The fastest breach in our game is asking families to go hungry while taking their grain for a private feast. Only people who learn of it react. Hearing the same story twice adds no second injury. Returning grain repairs the loss. Keeping later promises can rebuild trust.

**Unrest.** Compare [John's broken settlement, Richard II's two crises and the Kim successions](RULERS.md). Broken promises can rally opponents, and severe hardship can coexist with lasting rule. Our ordering of grievances is a play test. Let people petition, stay home in fear, leave or meet. A riot needs people who actually gather and a confrontation that escalates. Test the same shortage with shared rationing, an unexplained exemption and the king's feast. Check who knows and who turns up.

## “Make this happen”

At any point, say or type a request to Fate. “Bring the miller to me” sends for the real miller. If already in the hall, give him the floor. If the bridge is out, show where the summons stalled. For “I want a riot”, bring forward an existing dispute that could gather a crowd. Let the people decide how far it goes. With no plausible cause, report what's missing and keep the request pending until possible or withdrawn.

Record the exact request, tick, reign, request ID, relevant facts, attempt and outcome under **king-directed**. Link any resulting event to the request. Keep spontaneous events separate. Recheck conditions before acting, execute once across reloads and discard pending work on reset. Later solo play can distinguish Jaron's prompt from the choices his people made.

## Chronicle and reset

**Keep every reign.** Append one entry per world event, royal decision, offer, and every recommendation or action by the Chancellor and Marshal, including event selection and failed attempts. Each entry carries a reign ID, sequence number, world tick, actor and role, kind, cause, affected record IDs, exact words or action, and the resulting changes. Sequence breaks ties on the one clock. Corrections add entries. The opening snapshot plus ordered changes, including random draws, pending tasks and outside replies, recover the world at each step. Checkpoints only speed this up.

**Keep the other choices.** Save every offer as shown, in order, with a decision ID, each option's ID, wording, action, targets, parameters and conditions. Link the ruling to that offer, the precise pre-ruling state, random generator state and rules version. Record the selected ID, custom order, deferral or expiry separately. Preserve earlier offers if choices change. Unchosen options have no outcome. Spend nothing running them now. A later solo game can branch from the saved moment without changing the original.

**Reset to day one.** In one durable save, close the old reign and start a fresh ID from the untouched opening snapshot. Restore the clock, seed, people, locations, goods, laws, accounts, cases, adviser turns and scheduled work. Reject messages and orders from earlier reigns. Keep all chronicles and preferences. If saving fails, keep the current reign active and show the problem.

**Check.** Reset with 30d in the cashier's pouch. The old record still shows the transfer in progress and all offered alternatives. The new vault holds its opening 40d. A late handover from the old reign cannot debit it.

## Phone budget to test

Start with 12 named people, six locations and one case. Animate only people in view. Keep distant journeys as departure and arrival records. For the next ring, test 120 residents with a queue ordered by due time and ID. Save the clock, random seed, pending tasks, open cases and accounts together. Keep only current records and recent entries in phone memory. Load older chronicle pages on demand. Freeze world time while the tab is hidden for the first version.

On a real iPhone in landscape, aim for 30 frames per second with under 2 ms of simulation work on 95% of frames. Divide busy updates across frames without advancing the clock past unfinished work. Test a crowded market, a closed gate and a reload mid-payment. These are targets to measure.

**Pass conditions.** Replaying the decree pays once. Saving while the cashier walks loses no coins. An empty vault records arrears. A closed road never creates a second team. A substitute flour delivery averts the shortage. The offline path reaches the same physical result for the same orders.
