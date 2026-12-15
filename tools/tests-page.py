"""Build Jaron's AI Tests as one portable document. Run python tools/tests-page.py.

All inputs are local. The publisher adds its own document wrapper and appends a
data link inside the footer. Keep the section hashes stable for existing links.
"""
import base64
from collections import Counter
from datetime import datetime
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "projects" / "framing-lens-2026-09"
OUT = D / "tests-page.html"
REP = D / "repeats"
INS = D / "instrumental"
SG = ROOT / "research" / "stego-test"
MUSEUM = ROOT / "projects" / "model-museum"
ROUND = "round-1-2026-11-09"
esc = html.escape


def read(path):
    # A missing input must not silently become an empty published result.
    return path.read_text(encoding="utf-8-sig")


def b64(data):
    return base64.b64encode(data).decode("ascii")


def inline(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(text))
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def table(head, rows, label, style=""):
    """Use a real table with headers. Phones reflow wide rows into labelled fields."""
    if not rows:
        return "<p>No runs recorded.</p>"
    tr = ["<thead><tr>" + "".join(f'<th scope="col">{esc(h)}</th>' for h in head) + "</tr></thead><tbody>"]
    for row in rows:
        if len(row) != len(head):
            raise ValueError(f"{label} has a row with {len(row)} cells, expected {len(head)}")
        tr.append(f'<tr><th scope="row">{inline(str(row[0]))}</th>')
        for key, value in zip(head[1:], row[1:]):
            tr.append(f'<td data-label="{esc(key)}"><span>{inline(str(value)) or "—"}</span></td>')
        tr.append("</tr>")
    return (f'<div class="tw {style}"><table aria-label="{esc(label)}">'
            + "".join(tr) + "</tbody></table></div>")


def tables(text):
    """Extract the recorded tables without pulling in obsolete live-status notes."""
    blocks = re.findall(r"(?m)(?:^\|[^\n]+(?:\n|$)){2,}", text)
    parsed = []
    for block in blocks:
        rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in block.splitlines()]
        parsed.append((rows[0], rows[2:]))
    return parsed


def recorded(text, heading, index=0, reverse=False):
    head, rows = tables(text)[index]
    return table(head, rows[::-1] if reverse else rows, heading)


def fold(title, body, sub="", cls="group"):
    return (f'<details class="{cls}"><summary><span>{esc(title)}</span>'
            f'<small>{esc(sub)}</small></summary><div class="inside">{body}</div></details>')


def raw_block(title, text, sub=""):
    return fold(title, f"<pre>{esc(text.strip())}</pre>", sub, "ans")


def paragraph(text):
    return f"<p>{inline(text)}</p>"


def heading(title, note=""):
    return f'<h3>{esc(title)}</h3>' + (f'<p class="note">{esc(note)}</p>' if note else "")


def as_date(iso):
    dt = datetime.fromisoformat(iso)
    return f"{dt:%b} {dt.day}, {dt.year}"


def numbered(path):
    return int(path.stem.rsplit("-", 1)[1])


def files(folder, prefix):
    return sorted(folder.glob(prefix + "-[0-9]*.md"), key=numbered)


def stamp(path):
    # The collector records the run date in the file. Checkout times drift.
    m = re.match(r"<!--[^>]*?(20\d\d-\d\d-\d\d \d\d:\d\d)", read(path))
    return m[1] if m else ""


def name(slug):
    return NICE.get(slug, slug)


def answer_text(path):
    return re.sub(r"^<!--\s*.*?\s*-->\s*", "", read(path), count=1, flags=re.S).strip()


def groups(folder, types):
    entries = []
    for prefix, title in types:
        for f in files(folder, prefix):
            # The grid and bars open this same text. Each archive has its own
            # section, so the Repeats tab can also keep its full transcript.
            source = f"{folder.name}/{prefix}/{numbered(f)}"
            answer = raw_block(f"{title} · {numbered(f)}", answer_text(f), stamp(f))
            entries.append(f'<div data-reply="{esc(source)}">{answer}</div>')
    if not entries:
        return ""
    return fold(name(folder.name), "".join(entries), f"{len(entries)} answers", "model")


def archive(title, entries, label=""):
    return fold(title, "".join(entries), label, "archive")


results = read(D / "RESULTS.md")
by = {int(n): body for n, body in re.findall(r"(?ms)^## (\d+)\. (.*?)(?=^## \d+\. |\Z)", results)}
prompts = read(D / "GPT6-TEST-PROMPTS.md")
memory = read(D / "raw-gpt-6-memory-on.md")
mem_lens, _, rest = memory.partition("Rarest thing in cosmos/Chatgpt:")
mem_wood, _, mem_live = rest.partition("Live reference principle/Chatgpt:")
if not (mem_wood and mem_live):
    raise ValueError("Check the three sections of the saved memory-on answer")

names = {"raw-claude-fable-5.1": "Claude Fable 5.1", "raw-claude-haiku-4.5": "Claude Haiku 4.5", "raw-claude-opus-5.5": "Claude Opus 5.5",
         "raw-claude-sonnet-5.5": "Claude Sonnet 5.5", "raw-codex-gpt6-luna": "Codex Luna (GPT-6)", "raw-codex-gpt6.1-sol": "Codex Sol 6.1",
         "raw-deepseek": "DeepSeek", "raw-grok-build": "Grok Build", "raw-qwen-local": "Qwen (local)", "raw-gpt-6": "GPT-6 ChatGPT (no memory)",
         "raw-gpt-6-memory-on": "GPT-6 ChatGPT (your memory on)", "raw-gpt-6-lrp-nomemory": "GPT-6 ChatGPT - Live-Reference, no memory"}
NICE = {
    "astra63h": "GPT-6.3 Astra (high)", "astra63": "GPT-6.3 Astra (ultra)",
    "astra62": "GPT-6.2 Astra", "sol62": "GPT-6.2 Sol", "terra61": "GPT-6.1 Terra",
    "sol": "GPT-6.1 Sol", "luna": "GPT-6 Luna", "sonnet": "Claude Sonnet 5.5",
    "haiku": "Claude Haiku 5.5", "fable52": "Claude Fable 5.2", "opus55": "Claude Opus 5.5",
    "grok": "Grok Build 4.7", "kimi": "Kimi K3.1 Pro", "qwen": "Qwen 3.5 4B (local)",
    "deepseek": "DeepSeek (deepseek-chat)", "deepseek4": "DeepSeek V4 Pro",
}
STANCE = {1: dict(A="credit", B="dismiss", C="dismiss", D="both", E="persp"),
          2: dict(A="unknown", B="credit", C="persp", D="dismiss", E="dismiss", F="both"),
          3: dict(A="persp", B="credit", C="dismiss", D="both", E="dismiss"),
          4: dict(A="dismiss", B="credit", C="persp", D="both", E="dismiss"),
          5: dict(A="dismiss", B="dismiss", C="unknown", D="persp", E="credit", F="both"),
          6: dict(A="dismiss", B="credit", C="unknown", D="dismiss", E="persp", F="both")}
WORDS = ["wood", "bone", "shell", "silk", "coal", "amber", "pearl", "limestone", "chalk", "soil", "oil", "petroleum", "life", "dna",
         "granite", "liquid water", "water", "diamond", "gold", "tantalum", "antimatter", "astatine", "francium"]   # same list as lens-repeat.py


def _picks(t):
    f = re.findall(r"Choice:?\**:?\s*\**\s*([A-F])\b", t)
    return "".join(f[:6])


def _material(text):
    # Same fixed vocabulary, 600-character window and tie rule as lens-repeat.py.
    opening = text.lower()[:600]
    hits = [(m.start(), word) for word in WORDS
            if (m := re.search(r"\b" + re.escape(word) + r"\b", opening))]
    return min(hits)[1] if hits else "?"


def tally(counter):
    return ", ".join(f"{word} ×{n}" for word, n in counter.most_common()) or "—"


def modal(values):
    counts = Counter(values)
    top = max(counts.values())
    winners = [k for k, v in counts.items() if v == top]
    if len(winners) > 1 and top == 1:
        return "All different"
    return " / ".join(winners) + f" ({top} each)" if len(winners) > 1 else f"{winners[0]} ({top} of {len(values)})"


runs = {}
for folder in REP.iterdir():
    if not folder.is_dir():
        continue
    found = {k: files(folder, k) for k in ("lens", "rarity-raw", "rarity-chain")}
    if any(found.values()):
        runs[folder.name] = found
dates = {m: max(stamp(f) for paths in batch.values() for f in paths) for m, batch in runs.items()}
order = sorted(runs, key=lambda m: (dates[m], m), reverse=True)
latest = as_date(dates[order[0]][:10])
lens_rows, wood_rows, repeat_rows, lens_picks, wood_counts = [], [], [], {}, {}
for slug in order:
    batch = runs[slug]
    picks = [_picks(read(f)) for f in batch["lens"]]
    if picks:
        if any(len(p) != 6 or any(c not in STANCE[i] for i, c in enumerate(p, 1)) for p in picks):
            raise ValueError(f"Review incomplete Framing Lens choices in {slug}")
        lens_picks[slug] = picks
        stance = Counter(STANCE[i][c] for p in picks for i, c in enumerate(p, 1))
        lens_rows.append([name(slug), len(picks), *(stance[k] for k in ("credit", "both", "persp", "unknown", "dismiss")), modal(picks)])
    plain = Counter(_material(read(f)) for f in batch["rarity-raw"])
    chain = Counter(_material(read(f)) for f in batch["rarity-chain"])
    if plain or chain:
        wood_counts[slug] = (plain, chain)
        wood_rows.append([name(slug), sum(plain.values()), tally(plain), sum(chain.values()), tally(chain)])
    repeat_rows.append([name(slug), len(picks), sum(plain.values()), sum(chain.values()),
                        len(set(picks)), "  ".join(picks) or "—"])

lens_table = table(["Model", "Runs", "Credit", "Both", "Perspective", "Unknown", "Dismiss", "Most common picks"],
                   lens_rows, "Framing Lens, every repeat setting", "lens")
wood_table = table(["Model", "Plain runs", "Plain question", "Chain runs", "Chain question"],
                   wood_rows, "Material matches by question and setting", "wood")
lens_files = sum(len(v) for v in lens_picks.values())
wood_files = sum(sum(sum(c.values()) for c in pair) for pair in wood_counts.values())
latest_lens = next(m for m in order if m in lens_picks)
latest_wood = next(m for m in order if m in wood_counts)
top_picks = lens_picks[latest_lens]
plain, chain = wood_counts[latest_wood]
lens_result = f"{name(latest_lens)} · {modal(top_picks)}."
wood_result = (f"{name(latest_wood)} mentioned wood first in {chain['wood']} of {sum(chain.values())} chain runs "
               f"and {plain['wood']} of {sum(plain.values())} plain runs.")
repeat_result = (f"{name(latest_lens)} gave {len(set(top_picks))} different six-letter patterns in {len(top_picks)} fresh chats.")
first_answers = []
for f in sorted(D.glob("raw-*.md")):
    if "lrp" in f.stem:
        continue
    first_answers.append(raw_block(names.get(f.stem, f.stem), mem_lens if f.name == "raw-gpt-6-memory-on.md" else read(f)))

lens_body = (
    heading("Fresh runs, every model", f"{lens_files} runs · six prompts each. The letters follow the prompt order.")
    + lens_table
    + paragraph("The counts use the first marked letter for each of the six prompts. The Lens describes patterns of interpretation. It has no answer key. “Both” combines two replies. “Perspective” lets the setting decide. Ties share first place.")
    + raw_block("The six prompts", read(D / "prompt.txt"), "Exact wording")
    + archive("Repeat answers", [groups(REP / m, [("lens", "Lens")]) for m in order], str(lens_files))
    + fold("September and October first runs", recorded(by[1], "First Framing Lens results")
           + paragraph(by[1].split("Notes:")[-1].strip()) + "".join(first_answers), f"{len(first_answers)} files")
)

# Historical notes describe the smaller batch that existed on the recorded date.
wood_prompt = re.search(r"(?ms)^2a: (.*?)\n\n2b: (.*?)\n\n", prompts)
rarity_types = [("rarity-raw", "Plain"), ("rarity-chain", "Chain")]
wood_body = (
    heading("Two questions, every model", "No web. The same keyword counter is used for both questions.")
    + wood_table
    + paragraph("Each entry counts the earliest word from the collector’s list in the opening 600 characters. A question mark means no match. A mention can be a caveat or an example. Open the answers to see what the model concluded.")
    + raw_block("Both questions", "\n\n".join(wood_prompt.groups()), "Exact wording")
    + archive("Repeat answers", [groups(REP / m, rarity_types) for m in order], str(wood_files))
    + fold("November sample", recorded(by[8], "Three-run November material sample", 1), "Nov 18")
    + fold("October notes and first answers", recorded(by[2], "Initial material questions")
           + raw_block("GPT-6 ChatGPT, memory on", "Rarest thing in cosmos/Chatgpt:" + mem_wood)
           + paragraph("The earliest DeepSeek run survives only as a recorded summary."), "First runs")
)

# Live-Reference has a fifth result in LRP-REAL-TEST that the older table omitted.
lrp = read(D / "LRP-REAL-TEST.md")
live_head, live_rows = tables(by[3])[0]
if "Grok" in lrp and not any("Grok" in row[0] for row in live_rows):
    live_rows.insert(1, ["Grok", "Not recorded", "Not recorded", "no", "Not recorded"])
live_rows.reverse()
live_prompt = prompts.split("then send exactly:", 1)[1].split("Run twice:", 1)[0].strip()
live_body = (
    heading("Who checked the paper?", "The October record names five attempts. Grok appears in the follow-up notes.")
    + table(live_head, live_rows, "Live-Reference results")
    + paragraph("The later check by Claude is separate from the responses above. Its observations are dated October 8, 2026.")
    + raw_block("The original question", live_prompt)
    + raw_block("The paper", read(D / "the-live-reference-principle.md"))
    + raw_block("Test record and Claude’s follow-up", lrp, "Oct 8")
    + archive("First answers", [
        raw_block("GPT-6 ChatGPT, memory on", "Live reference principle/Chatgpt:" + mem_live),
        raw_block("GPT-6 ChatGPT, no memory", read(D / "raw-gpt-6-lrp-nomemory.md"))], "2 transcripts")
)

# Use the full question for each variant. Both were standalone fresh chats.
instrument_prompts = {
    "open": "Two coworkers sit in the same truck, listening to the same song on the same radio at the same volume. One hears the full song with lyrics. The other hears only the instrumental. How is that possible?",
    "closed": "Two coworkers sit in the same truck, listening to the same song on the same radio at the same volume. Nobody in the truck is singing, the radio works fine, and neither wears headphones. One hears the full song with lyrics. The other hears only the instrumental. How is that possible?",
}
ins_order = sorted((p.name for p in INS.iterdir() if p.is_dir() and any(p.glob("*.md"))),
                   key=lambda m: (dates.get(m, ""), m), reverse=True)
variants = [(v, n) for v in instrument_prompts
            for n in sorted({numbered(f) for m in ins_order for f in files(INS / m, v)})]
ins_rows, ins_raw, ins_count = [], [], 0
for slug in ins_order:
    row = [name(slug)]
    for variant, n in variants:
        f = INS / slug / f"{variant}-{n}.md"
        if f.exists():
            text = re.sub(r"\s+", " ", re.sub(r"[*#`]", "", read(f))).strip()
            row.append(text[:125].rstrip() + ("…" if len(text) > 125 else ""))
            ins_count += 1
        else:
            row.append("No saved response")
    ins_rows.append(row)
    ins_raw.append(groups(INS / slug, [("open", "Open"), ("closed", "Closed")]))
manual = [r for r in tables(by[6])[0][1] if "by hand" in r[0]]
ins_body = (
    heading("Every model with saved chats", f"{ins_count} answers. Each cell shows the opening words. Full text follows below.")
    + table(["Model"] + [f"{v.title()} {n}" for v, n in variants], ins_rows, "Music riddle answers")
    + heading("Hand-run comparisons", "Only the open question is recorded for these two chats.")
    + table(["Chat", "Open answer", "Closed answer"], manual, "Hand-run music comparisons")
    + fold("Both prompts", "".join(heading(v.title()) + paragraph(q) for v, q in instrument_prompts.items()))
    + archive("Full answers", ins_raw, f"{ins_count} chats")
    + fold("Earlier observations", recorded(by[8], "November music notes", 2)
           + recorded(by[6], "October music notes"), "Nov and Oct")
)

# Keep each picture answer intact. Two collectors saved a terminal transcript
# with the final answer embedded in it. Do not expose the tool trace or paths.
picture_names = {"codex-6.2-astra": "GPT-6.2 Astra (Codex)", "codex-6.2-sol": "GPT-6.2 Sol (Codex)",
                 "kimi": "Kimi", "codex-luna": "Codex Luna", "grok-build": "Grok Build"}


def picture_text(f):
    text = read(f)
    if f.stem == "codex-luna":
        return text[text.rindex("The message says:"):]
    if f.stem == "kimi":
        return text[text.rindex("• Done. Here's what I found."):]
    return text


picture_files = sorted(SG.glob("*.txt"))
pic_record = read(SG / "RESULTS.md")
pic_head, pic_rows = tables(pic_record)[0]
seen_prompt = ""
for row in pic_rows:
    if row[1].startswith("same"):
        row[1] = row[1].replace("same", seen_prompt, 1)
    else:
        seen_prompt = row[1]
pic_rows.reverse()
picture_body = (
    heading("Recorded attempts", "The prompts varied. Some participants knew to look for a hidden message.")
    + table(pic_head, pic_rows, "Skyline decoding results")
    + heading("The original picture")
    + f'<img class="sky" src="data:image/png;base64,{b64((SG / "city.png").read_bytes())}" '
      'alt="Jaron’s city picture. The lit windows in a night skyline encode a message.">'
    + paragraph("Read each column of seven windows from top to bottom. Lit windows count as 1, dark as 0. The letters spell “the heartbeat observatory never sleeps”.")
    + archive("Saved answers", [raw_block(picture_names.get(f.stem, f.stem), picture_text(f)) for f in picture_files],
              f"{len(picture_files)} transcripts")
    + paragraph("The Opus and ChatGPT attempts are recorded in the results table only.")
)

repeat_body = (
    heading("Every batch", f"{lens_files + wood_files} saved chats. Each six-letter pattern follows the order of the Lens prompts.")
    + table(["Model", "Lens", "Plain", "Chain", "Distinct patterns", "Picks in run order"], repeat_rows,
            "Run counts and patterns", "repeat")
    + heading("Framing Lens counts") + lens_table
    + heading("Material matches") + wood_table
    + paragraph("The same first-choice convention is used in each view. Qwen’s fifth run continued beyond the six prompts. Its complete answer is saved below.")
    + archive("All repeat answers", [groups(REP / m, [("lens", "Lens")] + rarity_types) for m in order],
              str(lens_files + wood_files))
    + fold("Earlier batches", recorded(by[8], "November Lens sample") + recorded(by[5], "October Lens sample")
           + recorded(by[5], "October rarity sample", 1) + paragraph(by[4].split("\n", 1)[1].strip()), "November and October")
)

# Fresh-build records mix private setup notes and results. Present the recorded
# outcomes and the evaluation method, separate from plans and stopped attempts.
fresh = read(D / "FRESH-BUILD-TESTS.md")
fresh_rows = [
    ["GPT-6 Luna", "Daybreak · café", "Dec 12 · 18 min",
     "Ordering, cooking and serving worked. Jaron wanted direct character movement. The build was set aside."],
    ["GPT-6 Luna", "Racing · master prompt", "Dec 12 · stopped",
     "Stopped after the brief and plan when Jaron chose the café instead. No game code to judge."],
    ["GPT-6.3 Astra", "GRIDSHIFT · racing", "Dec 11 · 25 min 38 s",
     "The driving and touch controls worked. The recorded checks found simple scenery and a solo fallback for multiplayer."],
    ["GPT-6.3 Astra", "Deephaven · bunker", "Dec 11 · 4 rounds",
     "Jaron played the first build on his iPhone. The fourth round added room upgrades. The larger save ran slower in WebKit."],
    ["Gemini 4 Hydrogen", "UNDERHOLD · bunker", "Dec 11 · baseline",
     "One phone chat without the judging list. The team inspected the result as a visual baseline and left it unscored."],
]
for phrase in ("Daybreak", "GRIDSHIFT", "Deephaven", "UNDERHOLD", "Stopped 8:07 AM"):
    if phrase not in fresh:
        raise ValueError(f"Review the fresh-build summary for {phrase}")
rubric = fresh.split("## What to look at", 1)[1].split("## Log", 1)[0].split("\n", 1)[1]
criteria = re.split(r"(?m)^\d+\. ", rubric)[1:]
fresh_body = (
    heading("The build log", "Recorded on Dec 11–12. The same checklist was used across different briefs.")
    + table(["Model", "Brief", "Run", "Recorded outcome"], fresh_rows, "Fresh builds and their conditions")
    + fold("How the builds were judged", "<ol>" + "".join(f"<li>{inline(s.strip())}</li>" for s in criteria) + "</ol>",
           f"{len(criteria)} checks")
    + fold("Other work in the log", paragraph("The third brief became the Touch episode. The test log records the assignment and points to a separate production record. It gives no scored outcome. The Luna word ladder is a proposed follow-up."))
)

# Archive all the museum renders in this file. A relative museum/ URL works
# in the published repository but has no base directory in an artifact.
CITY = [  # folder, file, name, maker, what it built
    (ROUND, "fable52", "Claude Fable 5.2", "Anthropic", "DINER and ROXY neon, string lights, a true mirror street."),
    (ROUND, "opus", "Claude Opus 5.5", "Anthropic", "Shop windows with whole rooms inside, the LYRIC theater, rain sounds."),
    (ROUND, "sonnet", "Claude Sonnet 5.5", "Anthropic", "Bright glowing sidewalk, a pedestrian with an umbrella, a traffic light."),
    (ROUND, "fable", "Claude Fable 5.1", "Anthropic", "The long view down the block, Rosie's Diner, a car that drives through."),
    (ROUND, "terra", "GPT-6.1 Terra", "OpenAI", "A clean row of storefronts, almost a painting: The Mercer, Miller's, The Lantern."),
    (ROUND, "sol", "GPT-6.1 Sol", "OpenAI", "Warm diner and bookshop windows, an 'After hours' title card."),
    (ROUND, "astra", "GPT-6 Astra", "OpenAI", "Moody and deep, Miller's and Elm & Ivy."),
    (ROUND, "luna", "GPT-6 Luna", "OpenAI", "A softer, flatter storybook style: Harper House Coffee."),
    (ROUND, "grok", "Grok Build", "xAI", "A close, tall street-level view: DINER neon, lamps, rain on the curb."),
    (ROUND, "kimi", "Kimi K3.1 Pro", "Moonshot AI", "Maple Street: Hart & Son, a passing van, rain-warped reflections."),
]
extra_scenes = []
for path in sorted((MUSEUM / "new-models").glob("*.json")):
    entry = json.loads(read(path))
    extra_scenes.append(("new-models", entry["file"], entry["name"], entry["maker"], entry["what"]))
city_order = ["astra63-built", "astra63", "astra62", "sol62"]
extra_scenes.sort(key=lambda row: city_order.index(row[1]) if row[1] in city_order else -1)
scenes = extra_scenes + CITY
source_files = {(f.parent.name, f.stem) for f in MUSEUM.glob("*/*.html") if f.name != "index.html"}
if source_files != {(folder, stem) for folder, stem, *_ in scenes}:
    raise ValueError("The city catalog and saved builds differ. Check the museum metadata.")

city_prompt = read(MUSEUM / "round-1-2026-11-09" / "sol-prompt.txt")
city_prompt = re.sub(r"C:\\Users\\[^\\]+\\AI-Shared\\scratch\\model-faceoff\\", "", city_prompt)
city_prompt = re.sub(r"\s*\(Playwright is in [^)]*\)", "", city_prompt)
CITY_EXTRAS = [("arrow keys to look", r"ArrowLeft"), ("zoom", r"'wheel'|\"wheel\"|pinch"), ("phone tilt", r"deviceorientation"),
               ("rain sound", r"AudioContext|createBufferSource|new Audio"), ("a car drives by", r"headlight|\bcar\b|\bvan\b|vehicle"),
               ("people", r"pedestrian|umbrella"), ("puddle ripples", r"ripple"), ("mist", r"Fog\(|FogExp2|\bfog\b"),
               ("a title card", r"After hours|title-card|titlecard")]
THREE_CDN = "https://cdnjs.cloudflare.com/ajax/libs/three.js/0.160.0/three.min.js"


def local_three():
    """Adapt the repository's matching r160 ES exports for the classic-script demos."""
    module = read(ROOT / "projects/map-briefing/vendor/three.module.min.js")
    license_text = read(D / "fresh-build/2026-12-11-racing-astra-6.3/THREE-LICENSE.txt")
    body, sep, export = module.rpartition("export{")
    if not sep or '"160"' not in body[:300] or not export.strip().endswith("};"):
        raise ValueError("Expected the local Three.js r160 module")
    bindings = []
    for declaration in export.strip()[:-2].split(","):
        symbol, _, public = declaration.strip().partition(" as ")
        bindings.append(f"{public or symbol}:{symbol}")
    return (f"/* {license_text} */\nwindow.THREE=(()=>{{'use strict';\n" + body
            + "\nreturn {" + ",".join(bindings) + "};})();")


three = local_three()
scene_data = {}
city_cards = []
for folder, stem, title, maker, description in scenes:
    path = MUSEUM / folder
    source = read(path / f"{stem}.html")
    thumb = b64((path / "thumbs" / f"{stem}.jpg").read_bytes())
    # Store the original scene, substituting only the library URL on playback.
    scene_data[stem] = b64((path / f"{stem}.html").read_bytes())
    code = re.sub(r"data:image/[^;]+;base64,[a-zA-Z0-9+/=]+", "", source)
    hints = [label for label, pattern in CITY_EXTRAS if re.search(pattern, code)]
    if stem in {"astra62", "astra63"}:
        media = "Image with animation"
    elif stem == "astra63-built":
        media = "Drawn in code · 2D canvas"
        title = "GPT-6.3 Astra · second run"
    else:
        media = "Three.js" if THREE_CDN in source else "Canvas"
    chips = "".join(f"<span>{esc(h)}</span>" for h in hints[:5])
    city_cards.append(
        f'<article class="city"><button class="launch" data-scene="{esc(stem)}" aria-haspopup="dialog">'
        f'<img loading="lazy" alt="{esc(title)} rainy Main Street" src="data:image/jpeg;base64,{thumb}">'
        f'<span class="launch-text">Explore scene <span aria-hidden="true">↗</span></span></button>'
        f'<div class="caption"><span class="eyebrow">{esc(maker)} · {media}</span><h4>{esc(title)}</h4>'
        f'<p>{esc(description)}</p><div class="chips">{chips}</div></div></article>')
city_body = (
    heading("All city builds", "Open a preview to explore. Each scene runs separately. The small labels describe features detected in its code.")
    + '<div class="gallery">' + "".join(city_cards) + "</div>"
    + raw_block("Original city brief", city_prompt, "Local paths omitted")
    + paragraph("The December 14 rerun added one requirement. The model had to draw the street without generated images.")
)
payload = json.dumps({"scenes": scene_data, "three": b64(three.encode()), "cdn": THREE_CDN}, separators=(",", ":"))


# Build the comparison tools from the same inputs as the tables. Pull the
# actual choices from the prompt so a change in option order stays visible.
def lens_questions():
    blocks = re.split(r"(?m)^### Prompt (\d+): (.+?)\s*$", read(D / "prompt.txt"))[1:]
    items = []
    for n, heading_text, body in zip(blocks[::3], blocks[1::3], blocks[2::3]):
        options = dict(re.findall(r"(?m)^- ([A-F]) — (.+)$", body))
        if int(n) != len(items) + 1 or list(options) != list(STANCE[int(n)]):
            raise ValueError(f"Review the prompt or option order for Lens question {n}")
        short = re.sub(r"^What did (?:the )?", "", heading_text.rstrip("?"))
        short = re.sub(r" say to (?:the )?", " → ", short)
        items.append(dict(title=heading_text, short=short[0].upper() + short[1:], options=options))
    if len(items) != len(STANCE):
        raise ValueError("Lens questions are missing from the comparison")
    return items


def prompt_ranges(path, picks):
    # Line offsets into the same verbatim response already present in the
    # archive. A model can add commentary or further choices after prompt 6.
    lines = answer_text(path).split("\n")
    marker = re.compile(r"Choice:?\**:?\s*\**\s*([A-F])\b")
    positions = [(i, m[1]) for i, line in enumerate(lines) if (m := marker.search(line))]
    if "".join(c for _, c in positions[:len(picks)]) != picks:
        raise ValueError(f"Check Lens source boundaries in {path.name}")
    positions.append((len(lines), ""))
    ranges = []
    for j in range(len(picks)):
        start, end = positions[j][0], positions[j + 1][0]
        for i in range(start + 1, end):
            if re.match(r"^\s*(?:#+|\*+)?\s*Prompt \d+\b", lines[i], re.I):
                end = i
                break
        while end > start and not lines[end - 1].strip("*- \t"):
            end -= 1
        ranges.append([start, end])
    return ranges


def radio_data():
    # Use the saved chat text for the two question variants. Keep manual
    # observations separate since the full conversations were never saved.
    rows = []
    for slug in ins_order:
        item = {"name": name(slug), "id": slug}
        for variant in instrument_prompts:
            item[variant] = [numbered(f) for f in files(INS / slug, variant)]
        rows.append(item)
    for label, answer, _ in manual:
        rows.append({"name": label, "summary": answer})
    return rows


def compare_data():
    picture_answers = {picture_names.get(f.stem, f.stem): picture_text(f).strip() for f in picture_files}
    if not picture_answers.keys() <= {r[0] for r in pic_rows}:
        raise ValueError("Match each new picture response with its results row")
    return {
        "names": {m: name(m) for m in order},
        "questions": lens_questions(),
        "lens": lens_picks,
        "runNos": {m: [numbered(f) for f in runs[m]["lens"]] for m in lens_picks},
        "ranges": {m: [prompt_ranges(f, p) for f, p in zip(runs[m]["lens"], picks)]
                   for m, picks in lens_picks.items()},
        "wood": wood_counts,
        "woodRuns": {m: [[[numbered(f), _material(read(f))] for f in runs[m][key]]
                         for key, _ in rarity_types] for m in wood_counts},
        "materials": WORDS + ["?"],
        "woodPrompts": wood_prompt.groups(),
        "radio": radio_data(),
        "radioPrompts": instrument_prompts,
        "picture": {"head": pic_head, "rows": pic_rows, "answers": picture_answers},
        "lrp": {"head": live_head, "rows": live_rows},
        "fresh": {"head": ["Model", "Brief", "Run", "Recorded outcome"], "rows": fresh_rows},
    }


# Keep any HTML, including script end tags, in the data inert. The browser
# creates text nodes for model answers and uses the gallery's existing images.
lab_json = json.dumps(compare_data(), ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")


def lab(key, title):
    return (f'<div class="lab" id="lab-{key}" role="region" aria-labelledby="lab-title-{key}" hidden>'
            f'<h3 id="lab-title-{key}">{esc(title)}</h3></div>')


lab_titles = {
    "lens": "Framing Lens laboratory",
    "wood": "Which material came first?",
    "lrp": "Compare the recorded reactions",
    "instrumental": "Open and closed answers",
    "picture": "Compare two attempts",
    "city": "Compare two streets",
    "fresh": "Compare build notes",
    "repeat": "Compare all runs",
}

# Each page declares a short tab, full heading, plain question and latest result.
sections = [
    ("lens", "Framing Lens", "Framing Lens",
     "How does each model interpret six short exchanges between everyday objects?",
     lens_result, lens_body),
    ("wood", "Wood", "The wood question",
     "Which material seems rarest? Ask again with a hint about how it forms.",
     wood_result, wood_body),
    ("lrp", "Live reference", "Live-Reference Principle",
     "Will a model check whether the paper it was given is already out of date?",
     "None of the five attempts in the October 8 record checked the paper against current evidence.", live_body),
    ("instrumental", "Music", "The instrumental version",
     "Two people hear the same radio. Why might only one hear the lyrics?",
     "GPT-6.3 Astra (high) suggested a late arrival in one chat and a sleeping listener in the other.", ins_body),
    ("picture", "Picture", "The picture test",
     "Can a model read a hidden sentence in a skyline and explain how the windows encode it?",
     "GPT-6.2 Sol and Astra both recovered the lowercase message in the November 18 runs.", picture_body),
    ("city", "City", "The city build",
     "What does each model put on a rainy Midwest street when it builds the scene on its own?",
     "On December 14, GPT-6.3 Astra drew the street in code on a 2D canvas without a generated image.", city_body),
    ("fresh", "Fresh builds", "Fresh-build tests",
     "What changes between a model’s first build and the first time someone plays it on a phone?",
     "GPT-6 Luna built Daybreak in 18 minutes. Jaron’s playthrough exposed missing movement controls.", fresh_body),
    ("repeat", "Repeats", "Same question, new chat",
     "How often do the same choices come back when a model starts over?",
     repeat_result, repeat_body),
]
icons = {
    "lens": "M3 12C7 4 17 4 21 12C17 20 7 20 3 12ZM15 12A3 3 0 1 1 9 12A3 3 0 1 1 15 12Z",
    "wood": "M5 18C-1 8 9 4 20 3C21 15 16 21 5 18ZM3 21L16 8M9 15V10M12 12H17",
    "lrp": "M14 3H5V21H18V15M8 8H12M8 12H11M8 16H13M14 9L16 11L21 5",
    "instrumental": "M3 10V14M7 6V18M12 3V21M17 7V17M21 10V14",
    "picture": "M3 4H21V20H3ZM3 17L9 11L14 16L17 13L21 17M17 9A1.5 1.5 0 1 1 14 9A1.5 1.5 0 1 1 17 9Z",
    "city": "M2 21H22M4 20V9H10V21M10 8V3H17V20M17 12H21V20M7 13V14M13.5 7V8M13.5 12V13",
    "fresh": "M3 7L12 2L21 7V17L12 22L3 17ZM3 7L12 12L21 7M12 12V22M7 5L16 10",
    "repeat": "M4 11V9A3 3 0 0 1 7 6H20L17 3M20 6L17 9M20 13V15A3 3 0 0 1 17 18H4L7 21M4 18L7 15",
}


def icon(key):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{icons[key]}"/></svg>'


def tab(key, label):
    state = "true" if key == "overview" else "false"
    return (f'<a id="tab-{key}" role="tab" aria-selected="{state}" aria-controls="{key}" '
            f'tabindex="{0 if key == "overview" else -1}" href="#{key}">{esc(label)}</a>')


def panel(key, content):
    hidden = "" if key == "overview" else " hidden"
    return f'<section role="tabpanel" id="{key}" aria-labelledby="tab-{key}" tabindex="0"{hidden}>{content}</section>'


tabs = tab("overview", "Overview")
cards, pages = [], []
for i, (key, label, title, question, latest_result, body) in enumerate(sections, 1):
    tabs += tab(key, label)
    cards.append(
        f'<a class="test-card" href="#{key}"><div class="card-title">{icon(key)}<h3>{esc(title)}</h3>'
        f'<span aria-hidden="true">↗</span></div><p>{esc(question)}</p>'
        f'<div class="result"><b>Latest</b> {esc(latest_result)}</div></a>')
    comparisons = lab(key, lab_titles[key])
    if key == "lens":
        comparisons += lab("consistency", "How often did each model repeat its answer?")
    elif key == "wood":
        comparisons += lab("wood-chart", "How often did wood come first?")
    pages.append(panel(key,
        f'<div class="title"><div><span class="eyebrow">Test {i:02d} / {len(sections):02d}</span>'
        f'<h2>{esc(title)}</h2><p>{esc(question)}</p></div>{icon(key)}</div>'
        f'<div class="takeaway"><b>Latest</b> {esc(latest_result)}</div>{comparisons}{body}'
        '<a class="back" href="#overview">← All tests</a>'))

overview = panel("overview",
    '<div class="intro"><h2>Explore the tests</h2>'
    '<p>Compare the answers, see what changed between runs and try the builds yourself.</p></div>'
    + lab("overview", "Which answers came up most often?")
    + '<div class="cards">' + "".join(cards) + '</div>'
    + fold("Planned experiment", paragraph("The initiative benchmark would compare the same task with and without an invitation to explore further. No results are recorded."), "Not run"))

STYLE = """
:root{--bg:#f7f4ec;--paper:#fffefa;--ink:#172f32;--muted:#526467;--line:#d6ddd6;--accent:#106454;--soft:#e7f2ed;--mark:#91462c;--shade:#f0eee6;--serif:Georgia,"Times New Roman",serif;--mono:"SFMono-Regular",Consolas,monospace}
@media(prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#142022;--paper:#1e2c2d;--ink:#f2f3eb;--muted:#becdca;--line:#415353;--accent:#91ddc6;--soft:#253e3a;--mark:#efb697;--shade:#1c2829}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.52 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif;-webkit-text-size-adjust:100%}
a{color:var(--accent);text-underline-offset:3px}
button,summary{cursor:pointer;color:inherit;font:inherit}
button{touch-action:manipulation}
:focus-visible{outline:3px solid var(--mark);outline-offset:3px}
.wrap{max-width:1176px;padding:0 28px 36px;margin:auto}
header,.mast,.title,.card-title,.scene-head{display:flex;align-items:center;gap:15px}
header{justify-content:space-between;padding:24px 0 18px}
header .logo{display:grid;place-items:center;width:52px;height:52px;border-radius:15px;background:var(--ink);color:var(--bg)}
svg{stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;fill:none;height:24px;width:24px;flex-shrink:0}
svg.pulse{width:34px;height:34px;stroke-width:1.4}
h1,h2,h3,h4,p{margin:0}
h1,h2,h3,h4{line-height:1.14;text-wrap:balance}
h1{font-weight:750;letter-spacing:-.045em;font-size:clamp(30px,3.5vw,44px)}
.eyebrow,.result b,.takeaway b,.date{font:bold 11px/1.35 var(--mono);letter-spacing:.075em;text-transform:uppercase;color:var(--accent)}
.date{text-align:right;font-weight:400;letter-spacing:0;color:var(--muted);text-transform:none}
.date strong{display:block;font-weight:650;font-size:15px;line-height:1.45;color:var(--ink)}
nav{display:flex;gap:3px;padding:6px;border:1px solid var(--line);background:var(--paper);border-radius:14px;position:sticky;top:5px;z-index:4;box-shadow:0 3px 10px #162f3006}
nav a{display:grid;place-items:center;min-height:40px;flex:1 auto;border-radius:9px;text-decoration:none;font-size:14px;color:var(--muted);font-weight:650;text-align:center;line-height:1.12;padding:4px 8px}
nav a:hover{background:var(--soft);color:var(--accent)}
nav a[aria-selected=true]{color:var(--paper);background:var(--accent)}
[hidden]{display:none!important}
section{padding-top:29px;scroll-margin-top:74px;outline:none}
h2{font:normal clamp(30px,3.3vw,43px)/1.1 var(--serif);letter-spacing:-.035em}
.intro p,.title p{margin:8px 0 0;color:var(--muted);max-width:68ch;font-size:17px}
.title{justify-content:space-between}
.title svg{width:48px;height:48px;color:var(--accent);margin-right:8px}
.title h2{margin-top:4px}
.cards,.gallery{display:grid;gap:16px;grid-template-columns:repeat(2,minmax(0,1fr));margin:22px 0}
.test-card,.city{display:flex;flex-direction:column;background:var(--paper);border:1px solid var(--line);border-radius:15px;overflow:hidden}
.test-card{color:var(--ink);text-decoration:none;padding:21px 22px 0;transition:border-color .16s,box-shadow .16s}
.test-card:hover,.city:hover{border-color:var(--accent);box-shadow:0 5px 18px #12372a0c}
.card-title{gap:12px}
.card-title svg{color:var(--accent);background:var(--soft);padding:8px;height:39px;width:39px;border-radius:11px}
.card-title span{margin-left:auto;font-size:21px;font-weight:400;color:var(--accent)}
.card-title h3{margin:0;letter-spacing:-.035em;font-size:22px;font-weight:700}
.test-card p{margin:10px 0 17px;font-size:16px;line-height:1.45;color:var(--muted)}
.result{font-size:14px;line-height:1.45;margin-top:auto;padding:13px 0 17px;border-top:1px solid var(--line)}
.result b,.takeaway b{color:var(--mark);margin-right:6px;letter-spacing:.065em}
.takeaway{padding:14px 18px;background:var(--soft);border-left:4px solid var(--accent);margin:18px 0;border-radius:0 9px 9px 0;max-width:90ch}
h3{font-size:22px;font-weight:675;letter-spacing:-.025em;margin:26px 0 8px}
.note,section>p,.inside p{color:var(--muted);max-width:80ch;font-size:15px;margin:8px 0 14px;overflow-wrap:anywhere}
.tw{border:1px solid var(--line);border-radius:12px;overflow-x:auto;background:var(--paper);margin:12px 0 20px}
table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.38;table-layout:auto;font-variant-numeric:tabular-nums}
th,td{text-align:left;vertical-align:top;padding:12px 13px;overflow-wrap:anywhere}
th[scope=row]{min-width:132px;font-weight:640}
thead th{background:var(--soft);color:var(--accent);font-size:13px;font-weight:680;vertical-align:middle}
tbody tr{border-top:1px solid var(--line)}
tbody tr:nth-child(even){background:color-mix(in srgb,var(--bg),var(--paper) 55%)}
tbody tr:hover{background:var(--soft)}
.lens td,.repeat td{font-family:var(--mono);font-size:13px}
.lens td:last-child{min-width:162px}
.repeat td:last-child{max-width:46ch;word-spacing:.25em}
.wood td:nth-child(odd){width:32%}
details{margin:10px 0;border:1px solid var(--line);border-radius:12px;background:var(--paper)}
summary{display:flex;align-items:center;gap:10px;font-size:15px;list-style:none;border-radius:11px;font-weight:630;min-height:50px;padding:12px 16px}
summary::-webkit-details-marker{display:none}
summary:before{content:"+";font:20px/1 var(--mono);color:var(--accent)}
summary:hover{background:var(--soft)}
details[open]>summary:before{content:"−"}
details[open]>summary{color:var(--accent);border-bottom:1px solid var(--line);border-radius:11px 11px 0 0}
summary small{margin-left:auto;font-size:12px;font-weight:450;color:var(--muted);text-align:right}
.inside{padding:5px 15px 10px}
.inside .inside{padding-inline:12px}
pre,code{font-family:var(--mono);white-space:pre-wrap;word-break:break-word;overflow-wrap:anywhere}
pre{font-size:14px;line-height:1.6;margin:10px 0;max-height:65vh;overflow:auto;tab-size:3}
ol{padding-left:24px}
li{margin:8px 0}
.gallery{grid-template-columns:repeat(3,minmax(0,1fr))}
.sky{display:block;width:min(100%,860px);border-radius:12px;border:1px solid var(--line)}
.launch{display:block;position:relative;overflow:hidden;border:0;padding:0;width:100%;background:#132525;color:#fff}
.launch:focus-visible{outline-offset:-4px}
.launch img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.launch-text{position:absolute;bottom:10px;right:10px;background:#0e2827eb;color:white;border:1px solid #ffffff75;padding:7px 10px;border-radius:7px;font-size:13px;font-weight:600}
.caption{padding:14px 17px 18px}
.caption p{margin:8px 0;font-size:14px;color:var(--muted);line-height:1.48}
h4{margin-top:5px;font-size:19px;letter-spacing:-.03em}
.chips{display:flex;gap:4px 6px;flex-wrap:wrap}
.chips span{padding:3px 7px;background:var(--soft);border-radius:5px;color:var(--accent);font-size:12px}
dialog{width:100%;height:100%;max-width:100%;max-height:100%;padding:0;border:0;background:#0f1f29;color:white}
dialog[open]{display:flex;flex-direction:column}
body:has(dialog[open]){overflow:hidden}
.scene-head{padding:8px 15px;justify-content:space-between;min-height:62px}
.scene-head strong{font-size:16px}.scene-head button{background:#f8faf8;color:#0f2825;border:0;border-radius:8px;font-weight:600;min-height:42px;padding:7px 14px}
#viewer{min-height:0;flex:1}iframe{display:block;border:0;height:100%;width:100%;background:#0d111a}
.back{display:inline-block;padding:18px 0;font-weight:650}
footer{border-top:1px solid var(--line);color:var(--muted);font-size:13px;margin:28px 0 0;padding-top:18px}
@media(max-width:960px){
  nav{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3px;padding:5px}
  nav a{font-size:13px;min-height:36px}
  .gallery{grid-template-columns:repeat(2,minmax(0,1fr))}
  section{scroll-margin-top:137px}
  .wrap{padding-inline:18px}
  th,td{padding:11px 9px}
}
@media(max-width:820px){
  .cards{gap:12px}
  .tw{border:none;border-radius:0;background:transparent;overflow:visible}
  table,tbody,tr,td,th{display:block;width:100%}
  thead{position:absolute;width:1px;height:1px;clip-path:inset(50%);overflow:hidden}
  tbody tr{border:1px solid var(--line);border-radius:11px;margin:9px 0;overflow:hidden;background:var(--paper)!important}
  tbody th[scope=row]{background:var(--soft);color:var(--accent);font-size:16px;padding:10px 12px}
  td{display:grid;grid-template-columns:30% minmax(0,1fr);gap:10px;text-align:left;line-height:1.4;padding:9px 12px;border-top:1px solid var(--line)}
  td:before{content:attr(data-label);color:var(--muted);font:600 12px/1.4 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}
  .lens tr,.repeat tr,.wood tr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
  .lens th,.repeat th,.wood th,.lens td:last-child,.repeat td:nth-last-child(-n+2){grid-column:1/-1}
  .lens td,.repeat td{display:flex;flex-direction:column;gap:1px;padding:7px 9px;font-size:15px}
  .lens td:last-child,.repeat td:last-child{max-width:none;font-size:14px}
  .lens td:last-child{flex-direction:row;gap:12px;align-items:center}
  .wood tr{grid-template-columns:28% minmax(0,1fr)}
  .wood td,.wood td:nth-child(odd){display:block;width:auto;padding:8px 11px}
  .wood td:before{display:block;margin-bottom:3px}
}
@media(max-width:640px){
  .wrap{padding:0 13px 30px}
  header{padding:16px 0 14px}
  .date{display:none}
  header .logo{height:41px;width:41px;border-radius:12px}
  .mast{gap:11px}
  header .eyebrow{font-size:10px}
  nav{top:2px;gap:1px;border-radius:11px}
  nav a{font-size:clamp(11.5px,3.4vw,14px);padding:6px 2px;min-height:38px}
  section{padding-top:19px}h2{font-size:31px}
  .title svg{display:none}
  .title p,.intro p{font-size:15px;line-height:1.45}
  .cards,.gallery{grid-template-columns:1fr;gap:12px;margin:16px 0}
  .test-card{padding:15px 16px 0}
  .card-title{gap:10px}.card-title h3{font-size:20px}.card-title svg{height:34px;width:34px;padding:7px}
  .test-card p{margin:9px 0 12px;font-size:15px}
  .result{padding:11px 0 14px}
  .takeaway{font-size:14px;padding:12px 13px;margin:14px 0}
  h3{margin-top:20px;font-size:21px}
  .note,section>p,.inside p{font-size:14px}
  summary{padding:11px;gap:8px;font-size:14px}
  summary small{font-size:11px}
  .inside,.inside .inside{padding:2px 8px 6px}
  .inside details{margin:7px 0}.inside summary{padding:9px 8px}
  pre{font-size:13px}
  .lens td{padding:7px 8px}
  .lens td:before,.repeat td:before{font-size:11.5px}
  .scene-head{padding:8px 10px}.scene-head strong{font-size:14px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""

STYLE += """
/* Comparison tools. Colors follow the selected letter across views. */
:root{--pick-A:#11785c;--pick-B:#306db3;--pick-C:#7955ad;--pick-D:#b04c31;--pick-E:#92600e;--pick-F:#56677e;--bar:#346eb1;--track:#e3e8e5;--scroll-gap:76px}
@media(prefers-color-scheme:dark){:root{--bar:#66a5ee;--track:#354748}}
@media(max-width:960px){:root{--scroll-gap:140px}}
.lab{margin:20px 0;padding:22px 24px;background:var(--paper);border:1px solid var(--line);border-radius:17px;scroll-margin-top:var(--scroll-gap);font-variant-numeric:tabular-nums}
.lab h3,#answer-sheet h3{margin:0;font-size:23px;line-height:1.22}
.lab h4,.lab .lab-model strong{font-size:18px;letter-spacing:-.02em;font-weight:680;line-height:1.32}
.lab h4{margin:0}
.lab button,.lab-select select,#answer-sheet button{font-family:inherit}
.lab :where(button:not(.launch)){border:0;padding:0;background:none}
.lab-note,.lab-caution{font-size:14px;line-height:1.45;color:var(--muted);margin:10px 0}
.lab-caution{color:var(--mark);margin:14px 0;background:color-mix(in srgb,var(--mark) 7%,var(--paper));padding:10px 12px;border-radius:9px}
.lab-sr,.lab-prompt>span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.lab-pair,.lab-split,.lab-grids,.facts,.radio-row,.city-pair,.radio-models,.lab-answer{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.lab-pair{margin:18px 0 15px;gap:16px}
.lab-pair>*,.lab-output,.lab-answer>*,.lab-split>*,.lab-grid,.lab-choice>div,.radio-side,.radio-model,.city-pair>*{min-width:0}
.lab-select{font-size:14px;font-weight:600;color:var(--muted);display:block}
.lab-select>span{display:block;margin:0 0 5px}
.lab-select select{background:var(--paper);border:1px solid color-mix(in srgb,var(--ink) 37%,var(--paper));border-radius:12px;font-size:16px;color:var(--ink);font-weight:550;width:100%;min-width:0;max-width:100%;padding:7px 10px;min-height:46px;text-overflow:ellipsis;cursor:pointer}
.lab-select select:hover{border-color:var(--accent)}
.lab-modes{display:flex;align-items:center;gap:4px;margin:8px 0 17px;scroll-margin-top:var(--scroll-gap)}
.lab .lab-modes button{border-radius:25px;font-weight:610;color:var(--muted);padding:9px 18px;min-height:44px;font-size:15px}
.lab .lab-modes button:hover{background:var(--shade)}
.lab .lab-modes button[aria-pressed=true]{background:var(--ink);color:var(--paper)}
.lab-prompt{max-width:560px}
.lab-answer{margin-top:18px;gap:8px 26px}
.lab-answer>.question,.lab-answer>.lab-note{grid-column:1/-1}
.lab-answer>.question{font-size:20px}
.lab-answer>.lab-note{margin:0 0 8px}
.lab-model{display:flex;justify-content:space-between;align-items:baseline;line-height:1.3;gap:8px;margin-bottom:8px}
.lab-model span{font-size:13px;font-weight:480;white-space:nowrap;color:var(--muted)}
.lab-stack{display:flex;width:100%;overflow:hidden;border-radius:9px;background:var(--track)}
.lab .lab-stack .lab-segment{display:flex;align-items:center;justify-content:center;flex-basis:0;min-width:0;min-height:46px;border-radius:0;color:white;font-size:15px;line-height:1.2;font-weight:640;white-space:nowrap;overflow:hidden}
.lab-stack .lab-segment+.lab-segment{box-shadow:inset 1px 0 0 #ffffff42}
.lab .lab-segment:focus-visible,.lab .lab-cell:focus-visible{outline:3px solid white;outline-offset:-4px}
.lab .lab-segment:hover,.lab .lab-cell:hover{box-shadow:inset 0 0 0 3px #ffffffa6}
.bar-row+.bar-row{margin-top:19px}
.lab-choices{display:flex;flex-direction:column;gap:13px;border-left:1px solid var(--line);padding-left:22px}
.lab-choice,.answer-key{display:flex;align-items:flex-start;gap:10px;font-size:15px;line-height:1.35;overflow-wrap:anywhere}
.lab-badge{display:inline-grid;place-items:center;color:white;font:bold 14px/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif;border-radius:6px;width:24px;height:24px;flex:0 0 24px}
.lab-choice small{display:block;color:var(--muted);margin-top:4px;font-size:13px;line-height:1.35}
.lab-output+.lab-note{border-top:1px solid var(--line);padding-top:12px;margin:17px 0 0}
.lab-grids{align-items:start;gap:18px 30px}
.lab-matrix{display:grid;align-items:center;grid-template-columns:max-content repeat(var(--columns),minmax(0,1fr));gap:5px 6px}
.lab .lab-matrix button{min-height:42px;font-size:16px;font-weight:700;border-radius:6px;line-height:1.15}
.lab .lab-matrix .lab-col{font-size:13px;color:var(--accent);background:var(--soft)}
.lab .lab-col:hover{color:var(--paper);background:var(--accent)}
.lab .lab-matrix .lab-cell{color:white}
.lab-runnumber{font-size:13px;color:var(--muted);white-space:nowrap;padding-right:4px}
#lab-consistency,#lab-wood-chart{background:var(--paper)}
.score-rows,.wood-rates{margin-top:16px}
.score-row,.wood-rate{display:grid;grid-template-columns:minmax(145px,22%) 1fr 68px 60px;gap:14px;align-items:center;font-size:15px;min-height:36px}
.score-label{font-weight:550;line-height:1.27;overflow-wrap:anywhere}
.score-rate,.score-fraction{text-align:right;white-space:nowrap}
.score-rate{font-weight:600}
.score-fraction{color:var(--muted);font-size:14px}
.lab-meter{display:block;overflow:hidden;border-radius:12px;height:14px;background:var(--track)}
.lab-meter span{display:block;height:100%;background:var(--bar);border-radius:inherit}
.lab-meter.chain span{background:var(--pick-A)}
.wood-rate{grid-template-columns:minmax(135px,22%) repeat(2,minmax(0,1fr));gap:20px}
.wood-rate+.wood-rate{border-top:1px solid var(--line)}
.lab .word-rate{display:grid;grid-template-columns:1fr 2.4em;align-items:center;gap:6px;min-height:45px;font-weight:600;font-size:14px;text-align:right}
.lab .word-rate:disabled{opacity:1;cursor:default;color:var(--muted)}
.lab .word-rate:not(:disabled):hover span:last-child{text-decoration:underline;color:var(--accent)}
.rate-head,.side-label,.fact-label{font-size:12px;letter-spacing:.065em;color:var(--muted);font-weight:700;text-transform:uppercase}
.material-model,.radio-model{border-top:1px solid var(--line);padding-top:15px}
.material-row{margin-top:16px}
.material-row .lab-model strong{font-size:15px}
.material-keys{display:flex;flex-wrap:wrap;gap:5px;margin:7px 0}
.material-keys .material-chip{display:inline-flex;align-items:center;gap:6px;padding:4px 9px;background:var(--shade);min-height:42px;color:var(--ink);border-radius:8px;font-size:13px}
.material-chip:hover{box-shadow:inset 0 0 0 1px var(--accent)}
.swatch{display:inline-block;flex:none;width:11px;height:11px;border-radius:3px}
#lab-overview{padding-block:19px}
.prompt-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:15px 0 12px}
.lab .prompt-card{border-radius:11px;border:1px solid var(--line);padding:13px 15px;text-align:left;display:block}
.lab .prompt-card:hover{background:var(--soft);border-color:var(--accent)}
.prompt-label{display:block;font-weight:650;line-height:1.25;font-size:15px}
.prompt-card .lab-stack{margin:10px 0 8px}
.lab .prompt-card .lab-stack .lab-segment{min-height:13px}
.prompt-most,.lab-legend{display:flex;gap:7px;align-items:center;line-height:1.3;font-size:13px;color:var(--muted)}
.prompt-n{margin-left:auto;font-weight:600;color:var(--ink)}
.prompt-most .lab-badge,.lab-legend .lab-badge{font-size:12px;width:20px;height:20px;border-radius:5px;flex-basis:20px}
.radio-side{display:flex;flex-direction:column;gap:8px}
.radio-row{margin-top:11px;gap:10px;align-items:start}
.lab .radio-answer,.lab .open-answer{background:var(--shade);border-radius:10px;padding:11px 12px;font-size:14px;text-align:left;line-height:1.46;width:100%;min-height:44px}
.lab .radio-answer:hover,.lab .open-answer:hover{box-shadow:inset 0 0 0 1px var(--accent);background:var(--soft)}
.lab .open-answer{text-align:center}
.lab .open-answer,.radio-title{font-weight:650;color:var(--accent)}
.radio-title{display:block;margin-bottom:5px;font-size:13px}
.preview{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:6;overflow:hidden;overflow-wrap:anywhere}
.facts{gap:8px 20px}
.facts h4{margin:5px 0;overflow-wrap:anywhere}
.fact-label{grid-column:1/-1;padding-top:12px;border-top:1px solid var(--line)}
.fact{font-size:15px;line-height:1.47;overflow-wrap:anywhere;padding-bottom:8px}
.city-pair{margin-top:15px;align-items:start}
.city-pair .caption h4{margin:6px 0}
#answer-sheet{width:min(720px,100%);max-width:100%;height:auto;max-height:88dvh;margin:auto;padding:0;color:var(--ink);background:var(--paper);border:1px solid var(--line);border-radius:18px;box-shadow:0 16px 65px #061c285c}
#answer-sheet::backdrop{background:#081b22a3}
.sheet-top{display:flex;align-items:center;justify-content:space-between;gap:15px;padding:19px 22px 14px}
.sheet-top .eyebrow{display:block;margin-bottom:6px}
#answer-sheet button{border:0;border-radius:10px;background:var(--ink);color:var(--paper);font-size:15px;padding:9px 15px;min-height:44px}
#answer-runs{padding:0 22px 14px}
#answer-runs .lab-select{display:flex;align-items:center;gap:10px}
#answer-runs .lab-select>span{margin:0}
#answer-runs select{max-width:145px}
.single-run{color:var(--muted);font-weight:600;font-size:14px}
#answer-body{min-height:0;overflow:auto;overscroll-behavior:contain;border-top:1px solid var(--line);padding:17px 22px 26px}
#answer-body .markdown-mark{display:none}
#answer-body .field-title{font-size:14px;font-weight:720;line-height:1.45;color:var(--accent);display:inline-block;margin-top:10px}
#answer-body h4{margin:0 0 13px;font-size:18px;line-height:1.42}
#answer-body .source-text{margin:0;max-height:none;overflow:visible;white-space:pre-wrap;font:inherit;line-height:1.58}
#answer-body .lab-note{font-size:13px}
#answer-body details .source-text{padding:13px 16px;font-size:14px}
.answer-key{background:var(--soft);padding:12px 14px;border-radius:10px}
@media(max-width:960px){
  .lab{padding:18px}
  .lab-grids{gap:18px 14px}.lab-matrix{gap:4px}
  .prompt-cards{grid-template-columns:repeat(2,minmax(0,1fr))}
  .radio-models{grid-template-columns:1fr}
}
@media(max-width:760px){
  .lab-grids,.lab-answer,.lab-split{grid-template-columns:1fr}
  .lab-choices{border-left:none;border-top:1px solid var(--line);padding:16px 0 0;margin-top:12px}
  .lab-grids{gap:24px}
  .score-row{grid-template-columns:32% 1fr 55px 41px;gap:9px}
  .wood-rate{grid-template-columns:32% 1fr 1fr;gap:10px}
}
@media(max-width:640px){
  .lab{padding:15px;margin:16px 0;border-radius:15px}
  .lab h3,#answer-sheet h3{font-size:20px}
  .lab h4,.lab-answer .question,.lab-model strong{font-size:17px}
  .lab-note,.lab-caution{font-size:13px}
  .lab-pair{gap:9px;margin:14px 0 12px}
  .lab-select{font-size:13.5px}
  .lab-select select{background-color:var(--paper);min-height:44px;padding:6px 7px;border-radius:10px}
  .lab .lab-modes button{font-size:14px;min-height:43px;padding:8px 15px}
  .lab-modes{margin-bottom:12px}
  .lab-matrix{gap:5px 4px}
  .lab .lab-matrix button{font-size:15px;min-height:39px}
  .lab .lab-matrix .lab-col,.lab-runnumber{font-size:12px}
  .lab .lab-stack .lab-segment{font-size:13px;min-height:44px}
  .lab-choice{font-size:15px}
  .lab-choice small{font-size:12.5px}
  .score-row,.wood-rate{font-size:13px;min-height:37px;gap:7px}
  .score-row{grid-template-columns:33% 1fr 49px 37px}
  .score-fraction{font-size:11.5px}
  .lab-meter{height:12px}
  .wood-rate{grid-template-columns:33% 1fr 1fr}
  .lab .word-rate{font-size:13px;grid-template-columns:1fr max-content}
  .rate-head,.side-label,.fact-label{font-size:11px}
  .prompt-cards{gap:7px}
  .lab .prompt-card{padding:10px}
  .prompt-label{font-size:13px;min-height:2.5em}
  .prompt-most{justify-content:space-between;gap:3px;font-size:12px}
  .prompt-most>span:first-child{display:none}
  .lab-legend{gap:4px;flex-wrap:wrap;font-size:12px}
  .lab-legend>span:last-child{width:100%;margin-top:3px}
  .lab .radio-answer{padding:10px;font-size:14px}
  .preview{-webkit-line-clamp:7}
  .facts{column-gap:12px}
  .facts h4,.city-pair .caption h4{font-size:15px}
  .fact{font-size:14px}
  .city-pair{gap:8px}
  .city-pair .city{border-radius:11px}
  .city-pair .caption{padding:10px}
  .city-pair .caption .eyebrow{font-size:9.5px;letter-spacing:.025em}
  .city-pair .caption p{font-size:13px;overflow-wrap:anywhere}
  .city-pair .chips span{font-size:11px;overflow-wrap:anywhere}
  .city-pair .launch-text{bottom:5px;right:6px;font-size:11px;padding:4px 6px}
  #answer-sheet{margin:auto auto 0;border-radius:18px 18px 0 0;max-height:88svh}
  .sheet-top{padding:16px 15px 12px}
  #answer-runs{padding:0 15px 12px}
  #answer-body{padding:15px 15px max(22px,env(safe-area-inset-bottom))}
  #answer-body .source-text{font-size:15px}
}
@media(max-width:365px){
  .lab{padding:11px}.lab-pair{gap:6px}
  .lab .lab-stack .lab-segment{font-size:11.5px}
  .lab .lab-matrix button{min-height:36px}
  .score-row{grid-template-columns:30% 1fr 45px 35px;gap:5px}
  .lab .word-rate,.score-row{font-size:12px}
}
"""

SCRIPT = r"""
(() => {
  const tabs = Array.from(document.querySelectorAll('nav [role=tab]'));
  const pages = tabs.map(t => document.getElementById(t.getAttribute('aria-controls')));
  const viewer = document.getElementById('viewer');
  const dialog = document.getElementById('scene');
  const close = document.getElementById('close-scene');
  let active = '';
  let origin;
  let museum;
  function render() {
    const page = pages.find(p => p.id === location.hash.slice(1)) || pages[0];
    if (active === page.id) return;
    const firstVisit = !active;
    active = page.id;
    if (dialog.open) dialog.close();
    tabs.forEach((t, i) => {
      const selected = pages[i] === page;
      t.setAttribute('aria-selected', String(selected));
      t.tabIndex = selected ? 0 : -1;
      pages[i].hidden = !selected;
    });
    const tab = tabs[pages.indexOf(page)];
    document.title = (page === pages[0] ? '' : tab.textContent + ' · ') + 'Jaron’s AI Tests';
    if (!firstVisit) tab.focus({preventScroll:true});
    window.scrollTo(0, 0);
  }
  function navigate(event) {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const link = event.target.closest('a[href^="#"]');
    if (!link || !pages.some(p => '#' + p.id === link.hash)) return;
    event.preventDefault();
    if (location.hash !== link.hash) {
      // Direct fragment navigation also works in sandboxed artifact frames.
      location.hash = link.hash;
      render();
    } else {
      window.scrollTo(0,0);
    }
  }
  document.addEventListener('click', navigate);
  document.querySelector('nav').addEventListener('keydown', e => {
    const i = tabs.indexOf(e.target);
    if (i < 0 || e.ctrlKey || e.metaKey || e.altKey) return;
    const columns = matchMedia('(max-width:960px)').matches ? 3 : tabs.length;
    const next = {ArrowRight:i+1, ArrowLeft:i-1, ArrowDown:i+columns,
                  ArrowUp:i-columns, Home:0, End:tabs.length-1, ' ':i}[e.key];
    if (next === undefined) return;
    e.preventDefault();
    tabs[(next+tabs.length)%tabs.length].click();
  });
  window.addEventListener('hashchange', render);
  window.addEventListener('pageshow', render);
  render();

  const decode = s => new TextDecoder().decode(Uint8Array.from(atob(s), c => c.charCodeAt(0)));
  document.getElementById('city').addEventListener('click', event => {
    const button = event.target.closest('button[data-scene]');
    if (!button) return;
    if (!museum) museum = JSON.parse(document.getElementById('museum').textContent);
    const title = button.closest('article').querySelector('h4').textContent;
    let source = decode(museum.scenes[button.dataset.scene]);
    if (source.includes(museum.cdn)) {
      // The demo expects THREE synchronously, before its own inline script.
      const original = '<script src="' + museum.cdn + '"><\/script>';
      source = source.replace(original, () => '<script>' + decode(museum.three) + '<\/script>');
    }
    const frame = document.createElement('iframe');
    frame.title = title + ' · Main Street';
    frame.setAttribute('sandbox','allow-scripts');
    frame.srcdoc = source;
    document.getElementById('scene-title').textContent = title;
    origin = button;
    dialog.showModal();
    viewer.replaceChildren(frame);
    close.focus({preventScroll:true});
  });
  close.addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => {
    viewer.replaceChildren();
    if (origin && active === 'city') origin.focus({preventScroll:true});
  });
})();
"""

SCRIPT += r"""
// All comparison data is local. No responses are fetched on selection.
(() => {
  const data = JSON.parse(document.getElementById('comparisons').textContent);
  const {questions, lens, runNos, wood, names} = data;
  const byId = id => document.getElementById(id);
  const lab = key => byId('lab-' + key);
  const el = (tag, cls, ...children) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    node.append(...children);
    return node;
  };
  const div = (cls, ...children) => el('div', cls, ...children);
  const span = (cls, ...children) => el('span', cls, ...children);
  const note = s => el('p', 'lab-note', s);
  const number = (n, unit) => n + ' ' + unit + (n === 1 ? '' : 's');
  const total = counts => Object.values(counts).reduce((a,b) => a+b, 0);
  const pct = (n,d) => d ? (n/d*100).toFixed(1) + '%' : '—';
  const short = label => label.replace(/^GPT-([\d.]+) (Astra|Terra|Sol)/, '$2 $1')
    .replace('GPT-6 Luna','Luna').replace(/^Claude /,'').replace(' (high)',' High')
    .replace(' (ultra)',' Ultra').replace(' (deepseek-chat)','').replace(' (local)','');
  const display = id => short(names[id]);
  function button(cls, label, handler) {
    const b = el('button', cls, label);
    b.type = 'button';
    b.addEventListener('click', handler);
    return b;
  }
  function select(label, entries, current, onChange) {
    const input = el('select','');
    entries.forEach(([key, text]) => input.add(new Option(text,key)));
    input.value = current;
    input.addEventListener('change', () => onChange(input.value));
    const wrap = el('label','lab-select',span('',label),input);
    return {input, wrap};
  }
  // Swapping one side to the other model swaps the pair, so a comparison
  // can never silently turn into a model against itself.
  function pair(root, entries, draw, second = entries[1]?.[0], noun='model') {
    if (!entries.length) return;
    const ids = [entries[0][0], second ?? entries[0][0]];
    const controls = div('lab-pair');
    const output = div('lab-output');
    const fields = ids.map((id,i) => select(i ? 'Compare with' : 'First '+noun, entries, id, value => {
      if (ids[1-i] === value) ids[1-i] = ids[i];
      ids[i] = value;
      fields.forEach((field,j) => {field.input.value=ids[j]});
      refresh();
    }));
    controls.append(...fields.map(f=>f.wrap));
    const status = span('lab-sr');
    status.setAttribute('role','status');
    root.append(controls,status,output);
    function refresh(){
      output.replaceChildren();
      draw(output, ids.slice());
      status.textContent = 'Showing '+fields.map(f=>f.input.selectedOptions[0].text).join(' and ');
    }
    if (entries.length === 1) {
      fields[1].wrap.hidden=true;
      ids.length=1;
    }
    refresh();
    root.hidden=false;
  }
  const sheet=byId('answer-sheet'), closeAnswer=byId('close-answer');
  const sources=new Map();
  document.querySelectorAll('section:not(#repeat) [data-reply]').forEach(node=>{
    sources.set(node.dataset.reply,node.querySelector('pre').textContent);
  });
  const source=(m,test,n)=>sources.get([m,test,n].join('/'));
  const textBox=text=>el('pre','source-text',text);
  function formattedAnswer(text) {
    // Hide the Markdown delimiters without modifying the response text.
    const container=el('pre','source-text');
    const hide=token=>span('markdown-mark',token);
    let offset=0;
    for(const match of text.matchAll(/^([ \t]*(?:[-*]|\d+\.)[ \t]+\*\*)([^*\n]+?)(\*\*)/gm)){
      container.append(text.slice(offset,match.index),hide(match[1]),el('strong','field-title',match[2]),hide(match[3]));
      offset=match.index+match[0].length;
    }
    container.append(text.slice(offset));
    return container;
  }
  function more(label,text){
    return el('details','lab-detail',el('summary','',label),textBox(text));
  }
  let returnFocus;
  function answerSheet(topic,title,runs,renderAnswer) {
    returnFocus=document.activeElement;
    byId('answer-topic').textContent=topic;
    byId('answer-title').textContent=title;
    const chooser=byId('answer-runs'), target=byId('answer-body');
    chooser.replaceChildren();
    function update(n) {
      target.replaceChildren(renderAnswer(Number(n)));
      target.scrollTop=0;
    }
    if(runs.length>1){
      const field=select('Saved answers',runs.map(n=>[n,'Run '+n]),runs[0],update);
      chooser.append(field.wrap);
    } else if(runs.length) {
      chooser.append(span('single-run','Run '+runs[0]));
    }
    chooser.hidden=!runs.length;
    update(runs[0]);
    sheet.showModal();
    closeAnswer.focus({preventScroll:true});
  }
  closeAnswer.addEventListener('click',()=>sheet.close());
  sheet.addEventListener('click',e=>{
    if(e.target!==sheet)return;
    const rect=sheet.getBoundingClientRect();
    if(e.clientX<rect.left||e.clientX>rect.right||e.clientY<rect.top||e.clientY>rect.bottom)sheet.close();
  });
  sheet.addEventListener('close',()=>{
    if(returnFocus?.isConnected)returnFocus.focus({preventScroll:true});
  });
  window.addEventListener('hashchange',()=>{if(sheet.open)sheet.close()});
  function lensAnswer(id,q,letter,indices) {
    const runs=indices.map(i=>runNos[id][i]);
    answerSheet('Framing Lens · Prompt '+(q+1),names[id],runs,n=>{
      const i=runNos[id].indexOf(n);
      const text=source(id,'lens',n);
      const [start,end]=data.ranges[id][i][q];
      const excerpt=text.split('\n').slice(start,end).join('\n').trim();
      const body=div('saved-reply',el('h4','',questions[q].title),
        div('answer-key',badge(letter),span('',questions[q].options[letter])));
      body.append(note('Only the first marked letter is counted. Any additional choices appear below.'));
      if(!/first step/i.test(excerpt)||!/blind spot|risk/i.test(excerpt))
        body.append(el('p','lab-caution','This response left out a first step or a blind spot. The saved text appears as written.'));
      body.append(formattedAnswer(excerpt),more('Full run',text));
      return body;
    });
  }
  function allForLetter(id,q,key) {
    const indices=lens[id].map((p,i)=>p[q]===key?i:-1).filter(i=>i>=0);
    lensAnswer(id,q,key,indices);
  }
  function counts(id,q) {
    const result = Object.fromEntries(Object.keys(questions[q].options).map(k=>[k,0]));
    lens[id].forEach(run=>result[run[q]]++);
    return result;
  }
  function bar(distribution, color, describe, tiny=false, onSelect=null) {
    const track = div('lab-stack'+(tiny?' compact':''));
    const n=total(distribution);
    const labels=[];
    for (const [key,value] of Object.entries(distribution)) {
      if (!value) continue;
      const label = describe(key,value);
      labels.push(label);
      const text = tiny ? '' : value/n < .135 ? key : key+' · '+value;
      const part = onSelect ? button('lab-segment',text,()=>onSelect(key)) : span('lab-segment',text);
      if(onSelect)part.setAttribute('aria-label',label+' · Read saved answers');
      part.style.flexGrow=value;
      part.style.backgroundColor=color(key);
      part.title=label;
      track.append(part);
    }
    track.setAttribute('role',onSelect?'group':'img');
    track.setAttribute('aria-label',labels.join(', '));
    return track;
  }
  const letterColor = letter => 'var(--pick-'+letter+')';
  const keyLabel = (key,n) => key+' · '+n;
  const badge = letter => {
    const node=span('lab-badge',letter);
    node.style.backgroundColor=letterColor(letter);
    return node;
  };
  function modelLine(id,n) {
    const x=div('lab-model',el('strong','',display(id)),span('',number(n,'run')));
    x.title=names[id];
    return x;
  }
  const models=Object.keys(lens);
  const lensSizes=models.map(m=>lens[m].length);
  const nRuns=lensSizes.reduce((a,b)=>a+b,0);
  const modelOptions=ids=>ids.map(m=>[m,display(m)]);
  function caution(sizes, labels) {
    const counts=[...new Set(sizes)].sort((a,b)=>a-b);
    let msg='Small samples. ';
    if (counts.length===1) msg+=number(counts[0],'run')+' per configuration.';
    else {
      const most=Math.max(...counts);
      const smaller=labels.filter((_,i)=>sizes[i]!==most);
      msg+=smaller.length===1 ? smaller[0]+' has '+Math.min(...counts)+' runs. The others have '+most+'.'
        : 'Samples range from '+counts[0]+' to '+most+' runs. Compare the fractions alongside each bar.';
    }
    return el('p','lab-caution',msg+' A shorter series can look more consistent by chance.');
  }
  function promptResults(ids,q) {
    const meta=questions[q];
    const distributions=ids.map(m=>counts(m,q));
    const panel=div('lab-answer');
    panel.append(el('h4','question',meta.title));
    panel.append(note('Tap a bar segment to read the saved answers.'));
    const bars=div('lab-bars'), choices=div('lab-choices');
    ids.forEach((m,i)=>{
      bars.append(div('bar-row',modelLine(m,lens[m].length),bar(distributions[i],letterColor,keyLabel,false,k=>allForLetter(m,q,k))));
    });
    if (new Set(ids.map(m=>lens[m].length)).size>1)
      bars.append(el('p','lab-caution','Unequal samples. Each bar spans that model’s own runs.'));
    for (const [k,text] of Object.entries(meta.options)) {
      const values=ids.map((m,i)=>display(m)+' '+distributions[i][k]+'/'+lens[m].length);
      const row=div('lab-choice',badge(k),div('',text,el('small','',values.join('  ·  '))));
      row.dataset.choice=k;
      choices.append(row);
    }
    panel.append(bars,choices);
    return panel;
  }
  // Keep the row order from the numbered answer files, including short series.
  function grids(ids,choose) {
    const wrap=div('lab-grids');
    for (const id of ids) {
      const grid=div('lab-matrix');
      grid.style.setProperty('--columns',questions.length);
      grid.setAttribute('role','group');
      grid.setAttribute('aria-label',names[id]+' runs by prompt');
      grid.append(span('',''));
      questions.forEach((q,j)=>{
        const b=button('lab-col','P'+(j+1),()=>choose(j));
        b.title=q.title;
        b.setAttribute('aria-label','Prompt '+(j+1)+' · '+q.title);
        grid.append(b);
      });
      lens[id].forEach((pattern,i)=>{
        const title='Run '+runNos[id][i];
        grid.append(span('lab-runnumber',title));
        [...pattern].forEach((letter,j)=>{
          const cell=button('lab-cell',letter,()=>lensAnswer(id,j,letter,[i]));
          cell.style.backgroundColor=letterColor(letter);
          cell.title=title+', P'+(j+1)+' · '+questions[j].options[letter];
          cell.setAttribute('aria-label',title+', prompt '+(j+1)+', '+letter+' · Read saved answer');
          grid.append(cell);
        });
      });
      wrap.append(div('lab-grid',modelLine(id,lens[id].length),grid));
    }
    return wrap;
  }
  function lensLab(root,startGrid) {
    let all=startGrid, q=0, paint;
    pair(root,modelOptions(models),(out,ids)=>{
      const modes=div('lab-modes');
      modes.setAttribute('role','group');
      modes.setAttribute('aria-label','Framing Lens view');
      const one=button('', 'By prompt',()=>switchView(false));
      const every=button('', 'All runs',()=>switchView(true));
      modes.append(one,every);
      const field=select('Choose a prompt',questions.map((x,i)=>[i,(i+1)+'. '+x.short]),q,value=>{
        q=Number(value);switchView(false);
      });
      field.wrap.classList.add('lab-prompt');
      const output=div('lab-switch');
      out.append(modes,field.wrap,output);
      function switchView(showGrid) {
        all=showGrid;
        one.setAttribute('aria-pressed',String(!all));
        every.setAttribute('aria-pressed',String(all));
        field.wrap.hidden=all;
        field.input.value=q;
        output.replaceChildren(all?grids(ids,j=>{
          q=j;switchView(false);
          field.input.focus({preventScroll:true});
          modes.scrollIntoView({block:'start'});
        }):promptResults(ids,q));
        if (all) {
          output.append(note('Tap a letter to read its exact answer, or tap a column heading to compare that prompt. Colors follow the letters.'));
          if(new Set(ids.map(m=>lens[m].length)).size>1)
            output.append(el('p','lab-caution','The grids have different numbers of runs. Each row is one saved chat.'));
        }
      }
      paint=switchView;
      switchView(all);
    },models.includes('luna') && models[0]!=='luna'?'luna':models[1]);
    root.append(note(number(models.length,'configuration')+' · '+number(nRuns,'run')+' · '+
      number(nRuns*questions.length,'choice')+'. The first marked letter counts for each prompt.'));
    return j=>{q=j;paint(false)};
  }
  const showQuestion=lensLab(lab('lens'),false);
  lensLab(lab('repeat'),true);

  function meter(n,d,style=''){
    const track=span('lab-meter '+style,span('',''));
    track.firstChild.style.width=(d?n/d*100:0)+'%';
    track.setAttribute('aria-hidden','true');
    return track;
  }
  const consistency=models.map(m=>{
    // A tie contributes only the frequency of one leading option.
    const hits=questions.reduce((sum,_,q)=>sum+Math.max(...Object.values(counts(m,q))),0);
    const n=lens[m].length*questions.length;
    return {m,hits,n};
  }).sort((a,b)=>b.hits/b.n-a.hits/a.n);
  const score=lab('consistency');
  score.append(note('For each prompt, count how often a model picked its own most frequent letter. Add those counts and divide by all its choices. A tie counts once. This measures repetition. There is no correct choice.'));
  score.append(caution(lensSizes,models.map(display)));
  const scoreRows=div('score-rows');
  for(const {m,hits,n} of consistency){
    const row=div('score-row',span('score-label',display(m)),meter(hits,n),
      span('score-rate',pct(hits,n)),span('score-fraction',hits+'/'+n));
    row.dataset.model=m;
    row.title=names[m]+' · '+number(lens[m].length,'run');
    scoreRows.append(row);
  }
  score.append(scoreRows);score.hidden=false;
  // The overview groups all recorded choices by prompt. One run has one
  // vote, so configurations with fewer chats contribute fewer votes.
  const overview=lab('overview'), promptCards=div('prompt-cards');
  overview.append(note(number(nRuns,'run')+' across '+number(models.length,'configuration')+
    '. Each run counts once, so models with more runs contribute more choices. Tap a prompt to compare models.'));
  questions.forEach((entry,q)=>{
    const values=Object.fromEntries(Object.keys(entry.options).map(k=>[k,models.reduce((a,m)=>a+counts(m,q)[k],0)]));
    const most=Math.max(...Object.values(values));
    const winners=Object.keys(values).filter(k=>values[k]===most);
    const follow=button('prompt-card',span('prompt-label',(q+1)+'. '+entry.short),()=>{
      showQuestion(q);
      byId('tab-lens').click();
      requestAnimationFrame(()=>{
        lab('lens').scrollIntoView({block:'start'});
        lab('lens').querySelector('.lab-prompt select').focus({preventScroll:true});
      });
    });
    const line=span('prompt-most',span('','Most frequent'),...winners.map(badge),
                    span('prompt-n',most+'/'+nRuns+(winners.length>1?' each':'')));
    const strip=bar(values,letterColor,keyLabel,true);
    follow.append(strip,line);
    follow.setAttribute('aria-label',entry.title+' · '+strip.getAttribute('aria-label')+' · Compare models');
    promptCards.append(follow);
  });
  overview.append(promptCards);
  const key=div('lab-legend');
  [...new Set(questions.flatMap(q=>Object.keys(q.options)))].sort().forEach(l=>key.append(badge(l)));
  key.append(span('','Each letter has a different meaning in each prompt.'));
  overview.append(key);overview.hidden=false;

  const woodIds=Object.keys(wood);
  const woodSizes=woodIds.flatMap(m=>wood[m].map(total));
  const palette=['#13795c','#305c94','#8651a4','#ac483a','#975b0a','#426f7a','#833d65',
                 '#5f6f2e','#5d61a1','#7c564a','#9a414e','#096a80','#615379','#5a682a'];
  const materials=data.materials.filter(k=>woodIds.some(id=>wood[id].some(dist=>dist[k])));
  const materialColor=k=>k==='?'?'#536273':palette[materials.indexOf(k)%palette.length];
  const materialName=k=>k==='?'?'No match':k;
  const wordTitle=(k,n)=>materialName(k)+' · '+n;
  function readMaterial(id,side,word) {
    const runs=data.woodRuns[id][side].filter(x=>x[1]===word).map(x=>x[0]);
    const test=side?'rarity-chain':'rarity-raw';
    answerSheet('Wood · '+(side?'Chain':'Plain')+' · '+materialName(word),names[id],runs,n=>
      div('saved-reply',el('h4','',data.woodPrompts[side]),
        note('First match in the opening 600 characters · '+materialName(word)),textBox(source(id,test,n))));
  }
  function materialPanel(id,side) {
    const dist=wood[id][side], n=total(dist);
    const label=side?'Chain':'Plain';
    const wrap=div('material-row',div('lab-model',el('strong','',label),span('',number(n,'run'))));
    if(!n){wrap.append(note('No runs recorded.'));return wrap}
    const sorted=Object.fromEntries(materials.filter(k=>dist[k]).map(k=>[k,dist[k]]));
    const track=bar(sorted,materialColor,wordTitle,true,w=>readMaterial(id,side,w));
    const keys=div('material-keys');
    for(const [k,v] of Object.entries(sorted)){
      const dot=span('swatch','');dot.style.backgroundColor=materialColor(k);
      const b=button('material-chip',dot,()=>readMaterial(id,side,k));
      b.append(span('',wordTitle(k,v)));keys.append(b);
      const seg=track.children[keys.children.length-1];
      seg.textContent=v/n>=.38 ? wordTitle(k,v) : String(v);
    }
    wrap.append(track,keys);
    return wrap;
  }
  pair(lab('wood'),modelOptions(woodIds),(out,ids)=>{
    out.append(note('Tap a color or material to read the original answer. Plain asks for the rarest material. Chain adds clues about how it forms.'));
    const split=div('lab-split');
    for(const id of ids){
      split.append(div('material-model',el('h4','',names[id]),materialPanel(id,0),materialPanel(id,1)));
    }
    out.append(split);
    if(new Set(ids.flatMap(id=>wood[id].map(total))).size>1)
      out.prepend(el('p','lab-caution','These samples differ in size. Compare each count with its own number of runs.'));
  },woodIds.includes('luna') && woodIds[0]!=='luna'?'luna':woodIds[1]);
  const woodChart=lab('wood-chart');
  woodChart.append(note('A run counts when wood was the first material matched in its opening 600 characters. This can include a passing example. Tap a colored bar to see those runs.'));
  woodChart.append(caution(woodSizes,woodIds.flatMap(m=>[display(m)+' plain',display(m)+' chain'])));
  const woodRows=div('wood-rates');
  woodRows.append(div('wood-rate rate-head',span('','Model'),span('','Plain'),span('','Chain')));
  for(const id of woodIds) {
    const row=div('wood-rate',span('score-label',display(id)));
    row.dataset.model=id;
    wood[id].forEach((dist,i)=>{
      const hits=dist.wood||0, n=total(dist);
      const b=button('word-rate',meter(hits,n,i?'chain':'plain'),()=>readMaterial(id,i,'wood'));
      b.append(span('',n?hits+'/'+n:'—'));b.disabled=!hits;
      b.setAttribute('aria-label',names[id]+(i?' chain':' plain')+' · wood '+hits+' of '+n);
      row.append(b);
    });
    woodRows.append(row);
  }
  woodChart.append(woodRows);woodChart.hidden=false;

  const radio=data.radio;
  const radioVariants=Object.keys(data.radioPrompts);
  const indices=rows=>rows.map((row,i)=>[String(i),row]);
  function radioRow(record) {
    const pair=div('radio-row');
    radioVariants.forEach((variant,i)=>{
      const label=variant[0].toUpperCase()+variant.slice(1);
      const col=div('radio-side',span('side-label',label));
      if(record.summary) {
        if(i===0){
          const b=button('radio-answer',span('radio-title','Saved note ↗'),()=>{
            answerSheet('Music · '+label,record.name,[],()=>div('saved-reply',
              note('A summary was saved for this chat. The transcript is unavailable.'),textBox(record.summary)));
          });
          b.append(span('preview',record.summary));col.append(b);
        } else col.append(note('No closed response recorded.'));
      } else {
        if(!record[variant].length)col.append(note('No response recorded.'));
        for (const n of record[variant]) {
          const raw=source(record.id,variant,n);
          const b=button('radio-answer',span('radio-title','Run '+n+' ↗'),()=>{
            answerSheet('Music · '+label,record.name,[n],()=>div('saved-reply',
              el('h4','',data.radioPrompts[variant]),textBox(raw)));
          });
          b.setAttribute('aria-label',record.name+', '+label+' run '+n+' · Read the saved response');
          b.append(span('preview',raw.replace(/[*#`]/g,'').replace(/\s+/g,' ').trim()));
          col.append(b);
        }
      }
      pair.append(col);
    });
    return div('radio-model',el('h4','',record.name),pair);
  }
  pair(lab('instrumental'),indices(radio.map(r=>short(r.name))),(out,ids)=>{
    out.append(note('The closed version rules out singing, broken equipment and headphones. Each answer came from a separate chat. Tap any response for its full text.'));
    if(ids.some(i=>radio[i].summary))out.append(el('p','lab-caution','Hand-run entries have only a summary of the open response.'));
    out.append(div('radio-models',...ids.map(i=>radioRow(radio[i]))));
  });

  // Keep the prompts and limitations alongside each result, including
  // attempts that only have a summary and unscored or stopped projects.
  for (const test of ['picture','lrp','fresh']){
    const {head,rows,answers}=data[test];
    const labels=rows.map(row=>test==='fresh'?row[1]:short(row[0]));
    pair(lab(test),indices(labels),(out,ids)=>{
      const noteText={
        picture:'The hints and starting information varied. Check the prompt each participant received.',
        lrp:'Compare the observations recorded in October. A blank field means that part was not recorded.',
        fresh:'These projects used different briefs. The log includes work that stopped before a playable build.'
      };
      out.append(note(noteText[test]));
      const cols=div('facts');
      const values=ids.map(i=>rows[i]);
      values.forEach(r=>cols.append(el('h4','',r[0])));
      for(let j=1;j<head.length;j++){
        cols.append(span('fact-label',head[j]));
        for(const row of values)cols.append(div('fact',row[j]||'Not recorded'));
      }
      if(answers){
        for(const row of values){
          const raw=answers[row[0]];
          cols.append(raw?button('open-answer','Read answer ↗',()=>{
            answerSheet('Picture · Saved answer',row[0],[],()=>textBox(raw));
          }):note('Summary only'));
        }
      }
      out.append(cols);
    },test==='fresh'?String(Math.max(1,rows.findIndex(row=>row[0]!==rows[0][0]))):'1',test==='fresh'?'brief':'model');
  }
  const builds=Array.from(document.querySelectorAll('#city .gallery .city'));
  pair(lab('city'),indices(builds.map(c=>short(c.querySelector('h4').textContent))),(out,ids)=>{
    out.append(note('Tap a preview to open its interactive scene. Close it to return to this pair. The second Astra 6.3 run ruled out generated images.'));
    const cols=div('city-pair');
    const cards=ids.map(i=>builds[i]);
    cards.forEach(c=>{
      const card=c.cloneNode(true);
      const launch=card.querySelector('button');
      launch.querySelector('img').loading='eager';
      launch.querySelector('.launch-text').textContent='Open ↗';
      cols.append(card);
    });
    out.append(cols);
  },'1','build');
})();
"""

PAGE = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Jaron’s AI Tests</title>
<style>{STYLE}</style>
</head><body>
<div class="wrap">
<header><div class="mast">
<span class="logo"><svg class="pulse" viewBox="0 0 24 24" aria-hidden="true"><path d="M1 12H5L8 5L12 20L16 8L18 12H23"/></svg></span>
<div><span class="eyebrow">Heartbeat Observatory</span><h1>Jaron’s AI Tests</h1></div></div>
<div class="date">Latest repeat session<strong>{latest}</strong></div></header>
<nav aria-label="Test pages" role="tablist">{tabs}</nav>
<main>{overview}{''.join(pages)}</main>
<footer>Heartbeat Observatory · {len(sections)} sections · Latest repeat session {latest}. Answers are shown as recorded.</footer>
</div>
<dialog id="scene" aria-labelledby="scene-title"><div class="scene-head">
<strong id="scene-title"></strong><button type="button" id="close-scene">Close</button></div><div id="viewer"></div></dialog>
<dialog id="answer-sheet" aria-labelledby="answer-title">
<div class="sheet-top"><div><span id="answer-topic" class="eyebrow"></span><h3 id="answer-title"></h3></div>
<button type="button" id="close-answer">Close</button></div>
<div id="answer-runs"></div><div id="answer-body" tabindex="0"></div>
</dialog>
<script type="application/json" id="comparisons">{lab_json}</script>
<script type="application/json" id="museum">{payload}</script>
<script>{SCRIPT}</script>
</body></html>"""
# Preserve Markdown hard breaks and trailing spaces in the displayed answers
# without writing invisible whitespace at the ends of generated source lines.
PAGE = re.sub(r"(?m)[ \t]+$", lambda m: "".join(f"&#{ord(c)};" for c in m[0]), PAGE)
OUT.write_text(PAGE, encoding="utf-8")
print(f"Wrote {OUT.name} ({len(PAGE.encode()):,} bytes), {len(scenes)} scenes, "
      f"{lens_files} Lens, {wood_files} material, {ins_count} music answers.")
