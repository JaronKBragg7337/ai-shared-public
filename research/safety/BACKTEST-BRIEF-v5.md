# Backtest brief: proposed safety scale v5 vs the live history (Sat 12/5/2026)

You work for Jaron's company, Heartbeat Observatory LLC. The folder is C:\Users\lilli\AI-Shared. READ-ONLY: change nothing and send nothing. Never open .env files, ~/.secrets or any key file.

## Read first
1. projects/safety-signal-page/SCALE-V5-PROPOSED-2026-12-05.md: the proposed scale (0 NORMAL ... 5 ACT) and its intent. It comes from Jaron's talk with Vex (ChatGPT) today.
2. state/safety-signal.md: the live history. 133 checks from 11/1 to 12/5/2026, oldest first, each with the level given, the boxes and the sources. The scale changed on 11/3; read those notes in the file.
3. The header of tools/safety_signal.py, and projects/safety-signal-page/SCALE-V4-MERGED.md: today's live rules.
4. Optional context: transcripts/satya-twin/ (Satya's daily notes) and research/convergence/ (Atlas).

## The job
Go through all 133 checks in time order. **For each one, use ONLY what that check and the earlier checks knew. No hindsight.** For each check:
- give the level the PROPOSED scale would have given;
- give the five tracks underneath: threat severity, evidence strength, geographic relevance to Fort Wayne / Indiana, the action it calls for, and the time window to act;
- compare it to the level actually given.

Then measure and explain:
- **Agreement:** how often the old and new levels match, and every place they differ, and why.
- **Lead time:** before the big moments, did the new scale reach PREPARE or READY earlier or later than the old one?
- **Missed alerts:** times the new scale stays low when acting early would have helped.
- **Unneeded disruption:** a 4 or 5 that later checks showed was not warranted.
- **Negative controls:**
  - Nov 14, Peoria: a local evacuation triggered a literal 5 with no order for Indiana, then it dropped on the all-clear;
  - Nov 11: Jaron lowered a 4 to a 3 after a get-ready moment;
  - find others.
- **De-escalation:** how fast stale or unconfirmed claims stop holding a level up. Count the same story from many outlets once. Tell the event's date apart from the report's date.
- **Geography:** how much of each level came from far-away events.

## Also answer
- **Gaps:** where the proposed definitions are vague. Write precise thresholds: what concretely moves 2 to 3, 3 to 4 (PRIORITY SHIFT) and 4 to 5 (ACT, hazard-specific: shelter vs leave).
- **Stale checks:** should Jaron get a notice when the checks STOP running, separate from level changes? Say how.
- **Security of the signal itself**, judged from the files (tools/safety_signal.py, how the phone buzz is sent):
  - Are safety messages authenticated?
  - Are the AIs that read untrusted outside news separated from anything with power to act?
  - Least privilege.
  - Offline recovery if the internet or the MSI goes down.

## Output
A markdown report in plain words with short sentences:
1. a summary of 10 lines or fewer;
2. the per-check table (date and time, old level, new level, the five tracks in short form, a one-line note);
3. the measures above;
4. the gaps and the precise thresholds you propose;
5. stale-check and security findings.
Label every claim as established, reported, disputed or hypothesis.
