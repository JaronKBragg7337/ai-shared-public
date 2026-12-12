# iPhone 1080p black stall - diagnosis (read-only, 2026-12-11)

What happened (Jaron, Fri 12/11 9:38 PM, iPhone Safari, /render/ "Run the full ladder"): 360p and 720p fine; at bottle 1920x1080 the counter stopped at "8/16 spp", canvas black, nothing more.

## Facts from the code
- Page: `C:/Users/lilli/Projects/heartbeat-observatory/render/index.html` `renderLadder` (line ~92-107). Loop: `R.pass(8)` then `await`, then repeat.
- `R.pass(n)` in `render/src/render.js` (line ~230): queues n whole-frame dispatches, one command buffer each, NO await between them, then waits on `queue.onSubmittedWorkDone()`. Each dispatch = the full image (`dispatchWorkgroups(ceil(w/8), ceil(h/8))`), one sample per pixel, up to 12 bounces. No tiles.
- The page and engine have NO device-lost handling that reaches the page: render.js only does `console.error` on `uncapturederror` and `device.lost` (lines ~46-47); index.html has no `lost`, no timeout, no watchdog. No timeout on `onSubmittedWorkDone` or `mapAsync`.
- A new device + all buffers is created for every ladder step (`createRenderer` per resolution, destroyed after); a 64x64 device (R0, used to build the scene/fluid) is never destroyed and stays alive.

## Timing estimate (one dispatch = one spp)
Measured today (page, iPhone): 640x360 = 74 ms/spp. Cost is per pixel, so:
- 640x360 (0.23 MP): ~74 ms/dispatch; batch of 8 = ~0.6 s
- 1280x720 (0.92 MP): ~300 ms/dispatch (4x); batch of 8 = ~2.4 s
- 1920x1080 (2.07 MP): ~670 ms/dispatch (9x); batch of 8 queued back to back = ~5.3 s of continuous GPU work
10/20 iPhone ladder (timeline line 813, out/NOTES.md): "1080p 64 spp in 39 s" = ~610 ms/spp; "bedroom 720p 64 spp in 32 s". So per-sample speed today (~670 est.) is within ~10% of October. The slowdown is NOT in per-sample cost.
(The PAID-RENDERS-PLAN.md file was not found under Projects/hb-render or AI-Shared; the numbers above come from timeline.md line 813 and hb-render/out/NOTES.md. The desktop Chromium numbers in NOTES.md, 22/80/163 ms, are a different machine.)

## Diff since 10/20 (site commits c593729f -> ed47f481, render/)
- `render.js`: +`R.autoExposure` and gbuf gets COPY_SRC. The phone-test page never calls autoExposure. No change to buffers per pixel or to `pass`.
- `tracer.wgsl`: +10 lines (two extra vec3 locals and one extra luminance clamp per sample). Negligible per-sample cost; a tiny register increase is possible but not shown.
- `index.html`: same as the engine's phone-test.html except ~9 lines (stamping).
- Rounds 9-10 are about the scene writer / interiors, not the bottle ladder. Conclusion: code change is very unlikely to be the cause by itself.

## Memory at 1080p (npix = 2.07 M)
accum 33 MB + gbuf 66 MB + pingA 33 + pingB 33 + out 8 + read 8 = ~180 MB, plus scene ~95 MB (589k tris pos/nrm/uv/BVH, my estimate from buffer layouts) plus textures plus the leftover R0 device. Roughly 300-400 MB of GPU memory, far under the 1 GB buffer limits shown, but the real limit on an iPhone is the whole tab/GPU process, not those limits. 10/20 shows the tab reloading at the 3.9M-triangle probe from memory, so memory pressure on this phone is real.

## Likely cause, ranked
1. A GPU job at 1080p was cut off or the device was lost (Safari/iOS GPU watchdog or memory pressure), and the page cannot see it. Evidence: the first 8-spp batch at 1080p finished (counter showed 8/16), then the second batch's `onSubmittedWorkDone` never returned and no error row appeared (a rejected promise would have printed "failed:"); the page has no lost-device handler, so a lost device = frozen counter. A black canvas fits too: the canvas holds the previous image until the end of the stage, so black means the canvas backing was also dropped (iOS clears canvas memory under pressure) or the page was suspended. 1080p is the only stage with a continuous ~5 s queue (8 x ~0.67 s) and the biggest buffers. Confidence: moderate, not proven (no console log from the phone).
2. Heat/battery/OS state on that evening vs 10/20 (the same code path was only ~10% from the October speed, and October passed 1080p 64 spp in 39 s with 8-spp batches, so the same batch size has worked before). Borderline workload that sometimes passes, sometimes not = the 5 s queue is too close to the limit. Not established.
3. iOS/Safari update since October changing WebGPU limits or watchdog behaviour. Not established; unknown which iOS he is on. There are public WebKit reports of iOS WebGPU trouble with several command buffers in flight: https://bugs.webkit.org/show_bug.cgi?id=311598 (developer says even 2 command buffers in flight triggered it on iOS and had to wait after every submit). A third-party guide says desktop GPU watchdogs trigger after ~10 s for a long shader (not an official source). The exact Apple watchdog threshold was not found in public sources. MDN: device.lost can happen for transient reasons; apps should try for a new device unless they destroyed it: https://developer.mozilla.org/docs/Web/API/GPUDevice/lost
4. Code regression in rounds 9-10: unlikely (see diff).

## NOT established
- Whether the device was lost (no console on the phone), or a Safari kill. 
- The actual watchdog time limit on his iPhone/iOS version; the iPhone model and iOS version.
- Whether re-running the same ladder fails again at 1080p (one run only).
- The scene memory figure is an estimate.
- The 10/20 "tab reload at the triangle probe" is a memory reload (page restarts); today's symptom is different (page alive, counter frozen), so it points to GPU-side loss rather than a tab kill - but both are memory/GPU-process limits.

## Fix plan (small, in order)
1. Say it plainly (render.js + index.html, ~30 lines): `device.lost.then` sets a flag and writes a visible row "The phone's GPU stopped (reason: ...). Showing the last good image." Wrap every `await` in a 20 s timeout (`Promise.race`) so a hang becomes an error. Also catch the uncaptured error into the page log.
2. Short GPU jobs (render.js `R.pass`, ~25 lines): await `onSubmittedWorkDone` after every dispatch at large sizes (WebKit report above), and split the frame into tiles/bands (e.g. 1920x1080 as 4-8 row bands via a y-offset uniform + smaller `dispatchWorkgroups`, needs 1 uniform field and a tracer.wgsl line `gid.y += P.yoff`) so no single job exceeds ~150-250 ms. Tile size picked from measured ms/spp (target <=200 ms).
3. Keep the last good image (index.html, ~10 lines): present a 4 spp preview / a snapshot (`R.finish`) every ~16 spp, and if the device is lost, show the latest one, not black.
4. Step down automatically (index.html, ~20 lines): on loss/timeout at a size, recreate the device once, resume at the next smaller size (1080p -> 720p), and report "1080p was too heavy on this phone".
5. Leaner memory (render.js, ~15 lines): destroy R0 after the scene is built, share one device across ladder steps (re-create only the size-dependent buffers), free `readBuf` early.
Total: about 100 lines in 3 files (render/src/render.js, render/src/tracer.wgsl, render/index.html; the same edits go to hb-render/src and web/phone-test.html).
Test (needs the phone, not the MSI GPU): rerun the ladder on the phone after the fix; check the page says the reason if it still fails.

## Checker corrections (skeptic pass, 2026-12-11)
Re-ran: git log/diff on render/ (site) and hb-render, read index.html, render.js, tracer.wgsl, fetched the WebKit bug.
1. Source for the 10/20 numbers: "timeline line 813, out/NOTES.md" -> timeline line 813 + build-ledger/2026-10-14.md lines 347-348. out/NOTES.md only has the desktop Chromium run. Why: NOTES.md does not contain the iPhone figures.
2. "bedroom 720p 64 spp in 32 s": "64 spp" is not in the source; it only says "bedroom 720p in 32 s". Removed. Also, "1080p 64 spp in 39 s" does not state the scene (bottle assumed) or whether 256 spp finished at 1080p.
3. "~670 ms/dispatch" and the 4x/9x batch times are my extrapolation from 74 ms/spp, not measurements. Labelled as such. (Sound check: 77 ms x 9 = 693, consistent with 10/20's 610.)
4. Diff coverage gap: the file diffed only c593729f -> ed47f481 (10/21 to 10/22). The code Jaron actually tested on 10/20 23:25 was hb-render ~02189f7/ca7b87a. Between that and the first site copy there is another change: tracer.wgsl +4/-2 (opaque-normal flip, one branch per hit; negligible), scene.js +42, and phone-test.html round 5 (results saved to localStorage and POSTed to /phone-results after each row, keeps full-res pixels `lastFull`, new Save button). None touches the pass loop; batch size is still Math.min(8, ...) exactly as on 10/20. Conclusion unchanged (a code regression is unlikely), but "no change to the page" was too strong: the page changed, just not in the render path. The extra retained memory is small (a few MB).
5. "tracer.wgsl +10 lines ... negligible per-sample cost; tiny register increase possible" - fine, but the round 9-10 and later change in hb-render (water v6/v7, 10/25-26) is not on the site copy; the site's bottle scene is unchanged since 10/21 (same 589k tris vs 590k/586k earlier). OK.
6. "R0 stays alive": confirmed (index.html line 113, never destroyed). Per-step device creation and `R.destroy()` confirmed. Lost/uncaptured handlers only console.error (render.js 47-48): confirmed. No timeout/watchdog in index.html: confirmed (the only setTimeout is yieldFrame and video playback).
7. Black canvas: present() is called only at the END of each stage, so black mid-1080p means the canvas was cleared after the 720p image was drawn (or the previous image was never the one shown). The file's explanation (iOS dropped the canvas backing / page suspended) is a guess, not shown. Also the 720p "112/256" screenshot cannot itself show a finished 720p image (present runs after 256). Stated as unestablished. Page reload is ruled out only if the rows survived; a reload would have shown "showing results saved..." text.
8. WebKit bug 311598: checked live. It is real and open (NEW): an llama.cpp WebGPU backend on iOS hung with as few as 2 command buffers in flight, no device-lost or error surfaced, waiting after every submit fixed it; combining ~64 compute passes into one command buffer also stabilized it. Caveat the file missed: our page ran 8 back-to-back single-dispatch buffers on 10/20 (Safari 26.6.1) and passed, so this alone does not explain a new failure; it only shows the no-error silent hang is a known iOS behaviour. "Developer says" -> the reporter, not a WebKit engineer.
9. Confidence: ranking 1 stays "moderate", but it is a hypothesis built on absence of an error, not on a captured log. Ranking 2 (heat/other-app memory pressure that evening) deserves equal weight, since the same code and same batch size passed before. Fix-plan items 1, 3 (visible lost message, last-good image, timeouts) are justified regardless; items 2 and 4 are speculative until the cause is seen.
