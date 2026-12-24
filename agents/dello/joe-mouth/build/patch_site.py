# the page's side of Joe's mouth. Everything here sleeps unless the day's file has "mouth" in it.   python patch_site.py <site folder>
import sys, re; W = sys.argv[1] + '/news/drawn/'
def edit(f, pairs):
    s = open(W + f, encoding='utf8').read()
    for a, b in pairs: assert s.count(a) == 1, (f, s.count(a), a[:70]); s = s.replace(a, b)
    open(W + f, 'w', encoding='utf8', newline='\n').write(s)
edit('js/people.js', [
 ("export async function person(A, who, env) {", "export async function person(A, who, env, bite) {"),
 ("mk.push('tip'); g.morphAttributes.position.push(T(g, F, 0, 3)); g.morphAttributes.normal.push(T(g, new Float32Array(P.length), 0, 3)); }          // the tip of the tongue goes up for L, T, D, N\n",
  "mk.push('tip'); g.morphAttributes.position.push(T(g, F, 0, 3)); g.morphAttributes.normal.push(T(g, new Float32Array(P.length), 0, 3)); }          // the tip of the tongue goes up for L, T, D, N\n"
  "if (k === 'skin' && bite) { const D = g.morphAttributes.position[mk.indexOf('open')].array, F = new Float32Array(P.length); for (let i = 0; i < p.n; i++) { const d = D[i * 3 + 1]; if (d > -.008) continue; const w = Math.min(1, -d / .026) * Math.exp(-(((P[i * 3 + 1] - p.lip + .0045) / .0078) ** 2) - (P[i * 3] / .021) ** 2) * (P[i * 3 + 2] > lips.z0 - .03 ? 1 : 0); F[i * 3 + 1] = .0014 * w; F[i * 3 + 2] = -.0062 * w; } mk.push('bite'); g.morphAttributes.position.push(T(g, F, 0, 3)); g.morphAttributes.normal.push(T(g, new Float32Array(P.length), 0, 3)); }          // f and v: the lower lip goes up and back to the teeth\n"),
 ("'browdown', 'tip'];", "'browdown', 'tip', 'bite'];"),
 ("const erf = x =>", """// ---- the mouth made from the sound itself (day.json has "mouth": 50 a second, one byte for each part of the face; pipeline/drawn/mouth.py)
export function mouthTrack(m, lines) {
  const s = atob(m.data), B = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) B[i] = s.charCodeAt(i); if (B.length !== m.n * m.ch.length) throw new Error('mouth data');
  const L = lines.filter(l => l.mo).map(l => [l.mo[2] - m.pre, l.mo[0], l.mo[1]]), C = m.ch.map(([k, top], i) => [k, top / 255, B.subarray(i * m.n, i * m.n + m.n)]);      // from (seconds of the show), first picture, how many
  return (U, t) => { let talk = 0; for (const k of ['open', 'part', 'smile', 'wide', 'purse', 'out', 'press', 'low', 'evert', 'up', 'tip', 'bite']) U[k] = 0;
    for (const [from, a, n] of L) { const f = (t - from) * m.fps; if (f <= 0 || f >= n - 1) continue; const i = Math.floor(f), u = f - i; for (const [k, z, b] of C) { const v = (b[a + i] + (b[a + i + 1] - b[a + i]) * u) * z; if (k === 'talk') talk = Math.max(talk, v); else U[k] += v; } }
    U.press += .42 * (1 - talk); U.smile += .06 * (1 - talk); return talk; };
}
const erf = x =>""")])
edit('js/room.js', [
 ("await person(A, w, envJ)", "await person(A, w, envJ, !!track)"),
 ("const live = mouth(U, jt ? L.lips : null, tt, joe === J.alien ? .85 : 1.08);", "const live = track ? track(U, t + Q.lead) : mouth(U, jt ? L.lips : null, tt, joe === J.alien ? .85 : 1.08);"),
 ("const Q = { R, S, cam,", "const Q = { lead: 0, R, S, cam,"),
 ("import { person, pic, mouth, drift }", "import { person, pic, mouth, mouthTrack, drift }"),
 ("{ who = 'joe', low = false, step = () => {} } = {}) {\n", "{ who = 'joe', low = false, step = () => {}, day = null } = {}) {\n  let track = null; if (day && day.mouth) try { track = mouthTrack(day.mouth, day.lines); } catch (e) { console.warn('mouth', e); }      // no mouth in the day's file, or a broken one: the old way\n")])
edit('player.js', [
 ("  function time() {\n", """  // days with "mouth" in them: the newest thing the sound card said in the last second is the closest to what is heard, and nothing is believed until it has moved once
  let reads = [], lastA = -1, lastN = 0; const fresh = () => { reads = []; lastA = au.currentTime; lastN = now(); };
  function heard(n, t) { const a = au.currentTime; if (!day || !day.mouth) return a; if (a !== lastA) { lastA = a; lastN = n; if (!reads.length) { base = a; wall0 = n; } reads.push(a - n, n); while (reads[1] < n - 1) reads.splice(0, 2); } else if (n - lastN > .35) { reads = []; return a; } if (!reads.length) return t; let b = -1e9; for (let i = 0; i < reads.length; i += 2) if (reads[i] > b) b = reads[i]; return b + n; }
  function time() {
"""),
 ("const a = au.currentTime; if (Math.abs(t - a) > .12)", "const a = heard(n, t); if (Math.abs(t - a) > .12)"),
 ("hold = false; mark(au.currentTime); say('playing'); };", "hold = false; mark(au.currentTime); fresh(); say('playing'); };"),
 ("{ who: src.who || 'alien', low });", "{ who: src.who || 'alien', low, day });"),
 ("    const t = time(), was = t + ' ' + W + ' ' + H;", "    { const n = now(); if (going && lastF) beat += (Math.min(.12, n - lastF) - beat) * .05; lastF = n; st.lead = Math.min(.09, .034 + beat / 2); }      // a picture reaches the eye a moment after it is drawn, so the mouth is drawn that much ahead\n    const t = time(), was = t + ' ' + W + ' ' + H;"),
 ("  let up = false; const old = [];", "  let lastF = 0, beat = .033; let up = false; const old = [];"),
 ("el.shoot = async t => { while (!st || !day) await new Promise(f => setTimeout(f, 50)); mark(t);", "el.shoot = async t => { while (!st || !day) await new Promise(f => setTimeout(f, 50)); st.lead = .02; mark(t);")])
