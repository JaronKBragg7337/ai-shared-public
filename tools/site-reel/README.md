# site-reel - scripted phone-screen videos of the site

Records heartbeatobservatory.com the way a phone user sees it, from a shot list. No screen capture:
the browser is headless and the page clock steps one frame at a time, so a busy MSI only makes the
recording slower, never choppy, and nothing on the MSI's screen can get into the video.

    cd tools/site-reel
    npm install                                  # once (playwright-core; browsers already in ms-playwright)
    node reel.mjs shots/test-20s.json            # -> out/test-20s.mp4 (1080x1920, 30 fps)
    node reel.mjs shots/x.json --fps 15          # quick draft

Shot list (JSON): base, fps, hide (CSS selectors to hide), shots:
- { "goto": "/tv/", "hold": 2 }               open a page, show it 2 s
- { "scroll": 900 | "#css", "dur": 2.5 }      smooth scroll to a y or an element
- { "hold": 1 }                               stay still
- { "tap": "#css", "hold": 2 }                finger dot, real tap, show the result
- { "eval": "js", "hold": 1 }                 run page JS (seed a game state, add a caption), then show it
- { "card": "Big text", "sub": "small", "dur": 2.5 }   text card (warm dark palette)

Engine: WebKit (iPhone Safari) by default; --engine chromium if a page needs it. WebGPU pages
(render/anything) can be shown but not run headless. Review motion with Grok (it watches video).
Made 10/24 (Claude) for the Heartbeat Observatory main post; reusable for every post.

Games and anything timed: put "freeze": true at the top of the shot list. Then the page clock moves only when a frame is
recorded (true 1x speed). Without it the clock also runs while screenshots are taken, so a game plays 2-7x too fast.
Example with seeded game states, captions and camera moves: shots/deephaven-trailer.build.mjs (12/11).
