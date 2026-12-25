# Spoken replies for Skydive

Skydive can type in a terminal but has no spoken-reply setting. This opens a window where every line typed is said out loud by the voice service that already
runs on this computer (`127.0.0.1:8848`, its own `/say` and `/health`). Nothing was installed and the service was not changed.

## Use it
1. Open PowerShell and run this once. Leave the window open:

       & "C:\Users\lilli\AI-Shared\agents\dello\skydive\say.cmd"

2. At `say>`, type the reply and press Enter. It answers `sent`. Quotes, `$` and `%` are fine here.
3. `/stop` stops Skydive's own speech (not Claude's). `/voice heart|bella|emma|michael|puck` changes the voice for that window. `/test` says a short test. `/quit` closes.

One reply without the window (waits until it has been spoken, then prints `SPOKEN` or `NOT SPOKEN` with the reason):

    node "C:\Users\lilli\AI-Shared\agents\dello\skydive\say.mjs" "All done."
    node "C:\Users\lilli\AI-Shared\agents\dello\skydive\say.mjs" --file "C:\path\reply.txt"

## Test it
1. Silent: `node "C:\Users\lilli\AI-Shared\agents\dello\skydive\say.mjs" --check` should print `READY`.
2. Out loud: open the window and type `/test`.

## Good to know
- **Wait 7 to 12 seconds for the sound.** The service is slow to start a line. Don't send it twice. Keep spoken replies to one or two short sentences.
- **Skydive may hear itself.** The sound comes out of the speakers, so pause its microphone or use headphones while it talks.
- Never type passwords, codes or private things here: they are read out loud.
- Symbols, links, emoji and code are cleaned up before speaking. Long replies go in pieces, with gaps between them.
- `NOT SPOKEN: the voice service is not running` means it is off. It starts by itself when a new Claude Code session opens.

## The voice
Default: `af_heart`, the highest-graded voice in this set (the maker's own grades: heart A, bella A-, emma B-, michael and puck C+, george C).
Samples: `samples/voices.m4a` (Heart, Bella, Emma, Michael, Puck). To change it for good, edit `let voice = VOICES.heart` in `say.mjs`.
Left out on purpose: `am_onyx` (Joe on the news) and `am_fenrir` (Zeus).

Tests: `node try.mjs` (text handling, silent). Made by Dello, Thu 12/24/2026.
