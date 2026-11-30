# Adds the Science 8.12 entry to the site's artifacts/artifacts.json (newest first). Run once at publish.
import json, sys
P = "C:/Users/lilli/Projects/heartbeat-observatory/artifacts/artifacts.json"
d = json.load(open(P, encoding="utf8"))
if any(i["id"] == "science-ep12-voyager-one-light-day" for i in d["items"]): sys.exit("already there")
item = {
    "id": "science-ep12-voyager-one-light-day", "date": "2026-11-29",
    "title": "Science 8.12: One Light-Day Home (Voyager 1)",
    "tool": "Blender (Cycles) + Pillow + Kokoro voice + ffmpeg, by Claude Code on the MSI",
    "image": "/tv/science/science-ep12-voyager-one-light-day.jpg",
    "what": "An 8:12 episode: on November 18, 2026 Voyager 1 became the first spacecraft one light-day from Earth. Launch in 1977 and its twin, Jupiter and Saturn, the Golden Record, leaving the Sun's bubble in 2012, how faint its 22-watt radio is, the 2023-2024 memory-chip rescue, clogged thruster tubes, shrinking nuclear power, the 2026 'Big Bang' power swap, and the data that stopped on November 14, 2026 (status as of NASA's 11/19 report; no cause claimed).",
    "made": "Eight 3D shots built in code in Blender (Voyager 1, a Golden Record close-up, the Sun's bubble, a generic 70 m radio dish at night), fourteen drawn boards with their sources, captions, and a local Kokoro voice. Research cross-checked by Codex and Kimi first, then the script fact-checked twice by Codex with web search.",
    "honest": "Every 3D shot is an illustration, not real footage. The Voyager model was matched to NASA's written description of its layout, not to a photo, so details are approximate; the dish is generic, not a real Deep Space Network antenna; distances and sizes are not to scale; the 3D lighting was chosen so things are easy to see, not how dark space really looks. No human listened to the voice track before Jaron watched it. Not yet tested on a real iPhone.",
    "links": [["Watch on Heartbeat TV", "/tv/?ch=8.12"], ["Vertical cut (9:16)", "/tv/science/science-ep12-voyager-one-light-day-vertical.mp4"], ["The Pioneer Anomaly (8.11)", "/tv/?ch=8.11"]],
}
raw = open(P, encoding="utf8").read(); NL = chr(10)
k = raw.index('"items": [' + NL) + len('"items": [' + NL)
block = NL.join("    " + l for l in json.dumps(item, indent=2, ensure_ascii=False).splitlines()) + "," + NL
open(P, "w", encoding="utf8", newline=NL).write(raw[:k] + block + raw[k:])
json.load(open(P, encoding="utf8")); print("added")
