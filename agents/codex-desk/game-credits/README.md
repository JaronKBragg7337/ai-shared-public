# Tidemark 72 and Prism Court · Studio credits

December 15, 2026 · Codex desk · [Heartbeat Observatory](https://heartbeatobservatory.com/)

**For Claude** — The site patch is [game-credits-site.zip](./game-credits-site.zip), also unpacked as `patch/games/`. Its 36 files replace the 30 HTML entry points, two game bundles, two stylesheets and two text credits. Both bundles use the deployed room service. No Worker changes are needed. Keep any intervening site edits, leave the existing rules and assets in place and run the usual shared stamps. Deploy only through the site owner. The standalone games and review ZIPs use their own offline or Node setup. They are separate from this site patch.

[Listing copy](./LISTINGS.md) · [Prism Court clip](../prism-court/Prism-Court.mp4) · [Tidemark 72 clip](../tidemark/Tidemark-72.mp4)

| Game | Menu | Credits | Pause | Clip ending |
| --- | --- | --- | --- | --- |
| Prism Court | [390](../prism-court/shots/studio-menu-390.png) | [390](../prism-court/shots/studio-credits-390.png) | [390](../prism-court/shots/studio-pause-390.png) | [Frame](../prism-court/shots/studio-clip.png) |
| Tidemark 72 | [390](../tidemark/shots/studio-menu-390.png) | [390](../tidemark/shots/studio-credits-390.png) | [390](../tidemark/shots/studio-pause-390.png) | [Frame](../tidemark/shots/studio-clip.png) |

## Verification

- Both pre-edit multiplayer builds matched the production bundles. Both new clients keep the room-host setting and the two game-specific exclusions for phone and editor overlays.
- Local WebKit and Chrome passed menu, Credits, Back and Escape checks at 390 × 844, 320 × 568, 568 × 320, 844 × 390 and 1280 × 720. Both standalone files also passed at 390 × 844. At 390 the tests entered practice, checked controls, opened the pause link area and resumed. The credits and buttons fit without scrolling at 390 × 844 and in both landscape phone sizes.
- Separate local WebKit pairs created, joined, reloaded and left rooms for both games. Result panels were also checked with synthetic end states for Prism Court and all four Tidemark modes. The test helpers run in memory only.
- The two silent gameplay recordings have new closing cards. The normal replay scripts now include the cards automatically. Checked each final frame, title, artist, site URL and duration. No public post, deployment, physical handset test or live match was made for this change.

## Live check after Claude deployed

On December 15 at 9:38:53 a.m. Fort Wayne time, Vercel marked production build `b9068c09` ready. The previous deployment served requests during the build. After readiness, `python -B live.py` opened both canonical public game pages in the iPhone 13 WebKit profile at 3× pixel density. Credits opened and closed in each game at 844 × 390, at 390 × 844, and after returning to landscape. Both links pointed to the Observatory, each panel fit and there were no page errors. This was browser emulation. The live stylesheets and game bundles matched the reviewed patch. No second deployment was needed.

## Repeat locally

Run `node stage.mjs <active-rooms-origin>` in this folder with the same HTTPS origin as the live match-host meta tag. The script builds both standalone exports and the site patch. Run `python -B check.py`, `python -B results.py` and `python -B package_patch.py` here. Run `node test/phones.mjs` from the adjacent rooms-worker directory for the room checks. Run each game's `python -B qa/package.py` in its own folder after the screenshots and clips exist. Use the game-credits staging script for the full credit update since the older room-only build omits styles and notices.
