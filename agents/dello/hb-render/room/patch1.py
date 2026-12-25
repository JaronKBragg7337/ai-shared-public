import re
def sub(p,pairs):
    s=open(p,encoding='utf8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
    for a,b in pairs: assert s.count(a)==1,(p,s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s)
# ---------- the tracer ----------
sub('src/tracer.wgsl',[
('  wet2: vec4f,      // wet surface: albedo multiplier when fully wet, damp (matte) roughness, roughness under water lying on top, unused\n};',
'''  wet2: vec4f,      // wet surface: albedo multiplier when fully wet, damp (matte) roughness, roughness under water lying on top, unused
  // ---- only read when a scene asks for the pieces below (scene.look) ----
  opt: vec4f,       // clamp for bounced light (0 = a quarter of the clamp), haze density per metre, mean sky luminance, unused
  sun: vec4f,       // direction toward the sun, w = its luminance on a surface facing it
  hz0: vec4f,       // haze box min, w = how strongly haze scatters forward (g)
  hz1: vec4f,       // haze box max, w unused
  hzc: vec4f,       // haze colour
};

// Pieces a scene can switch on. Off = compiled out, so a scene that does not ask renders exactly as before.
override USE_PICK: bool = false;   // ask the light that matters most here, and sample the sky through its opening
override USE_HAZE: bool = false;   // light scattered by thin air inside a box
override USE_THIN: bool = false;   // cloth, leaves, shavings: light passes through
override USE_COAT: bool = false;   // coloured varnish that takes light away from what is under it
override USE_METAL: bool = false;  // give rough metal back the light one bounce loses
override USE_WEAR: bool = false;   // rubbed edges, dirt in the gaps, dust, no two pieces alike'''),
('  extra2: vec4f, // sheen, sheen tint, clearcoat, clearcoat roughness\n};',
'''  extra2: vec4f, // sheen, sheen tint, clearcoat, clearcoat roughness
  extra3: vec4f, // thin (share of light that passes through), varnish tint rgb
  extra4: vec4f, // wear, dirt, piece-to-piece variation, dust
  extra5: vec4f, // worn colour rgb, worn roughness
  extra6: vec4f, // dirt colour rgb, large soft patches
};'''),
('  sheen: f32, sheenTint: f32, cc: f32, ccRough: f32\n};',
'''  sheen: f32, sheenTint: f32, cc: f32, ccRough: f32, thin: f32, coat: vec3f
};

// smooth noise in space, for wear and dirt (0..1)
fn hash3(c: vec3i) -> f32 {
  var h = (u32(c.x) * 73856093u) ^ (u32(c.y) * 19349663u) ^ (u32(c.z) * 83492791u);
  h = (h ^ (h >> 13u)) * 1274126177u; h = h ^ (h >> 16u);
  return f32(h & 0xffffffu) * (1.0 / 16777215.0);
}
fn noise3(p: vec3f) -> f32 {
  let i = vec3i(floor(p)); let f = p - floor(p); let u = f * f * (3.0 - 2.0 * f);
  let a = mix(mix(hash3(i), hash3(i + vec3i(1, 0, 0)), u.x), mix(hash3(i + vec3i(0, 1, 0)), hash3(i + vec3i(1, 1, 0)), u.x), u.y);
  let b = mix(mix(hash3(i + vec3i(0, 0, 1)), hash3(i + vec3i(1, 0, 1)), u.x), mix(hash3(i + vec3i(0, 1, 1)), hash3(i + vec3i(1, 1, 1)), u.x), u.y);
  return mix(a, b, u.z);
}
fn fbm(p: vec3f) -> f32 { return (noise3(p) + 0.5 * noise3(p * 2.03 + 11.7) + 0.25 * noise3(p * 4.1 + 5.3) + 0.125 * noise3(p * 8.3 + 3.1)) / 1.875; }
fn corner3(w: f32) -> vec3f { let k = u32(w); return vec3f(f32(k & 255u), f32((k >> 8u) & 255u), f32((k >> 16u) & 255u)) * (1.0 / 255.0); }'''),
('  s.sheen = M.extra2.x; s.sheenTint = M.extra2.y; s.cc = M.extra2.z; s.ccRough = max(M.extra2.w, 0.03);\n  return s;',
'''  s.sheen = M.extra2.x; s.sheenTint = M.extra2.y; s.cc = M.extra2.z; s.ccRough = max(M.extra2.w, 0.03);
  s.thin = 0.0; s.coat = vec3f(1.0);
  if (USE_THIN) { s.thin = M.extra3.x; }
  if (USE_COAT) { s.coat = M.extra3.yzw; }
  if (USE_WEAR && (dot(M.extra4, vec4f(1.0)) + M.extra6.w) > 0.0) {
    // corner values from the model: x = on an edge people touch, y = how open the spot is, z = this piece's own number
    let k = corner3(nrms[t * 3u].w) * w + corner3(nrms[t * 3u + 1u].w) * h.u + corner3(nrms[t * 3u + 2u].w) * h.v;
    var a = s.albedo; var r = s.rough;
    // no two pieces alike, and large soft patches so a repeating picture stops looking stamped
    let one = (k.z - 0.5) * 2.0 * M.extra4.z;
    let two = (fract(k.z * 7.31) - 0.5) * M.extra4.z;
    a *= (1.0 + one) * vec3f(1.0 + two * 0.35, 1.0, 1.0 - two * 0.45);
    if (M.extra6.w > 0.0) { let b = fbm(s.p * 2.3 + k.z * 31.0) - 0.5; let c = fbm(s.p * 9.0 + k.z * 17.0) - 0.5; a *= 1.0 + (b * 1.3 + c * 0.6) * M.extra6.w; r *= 1.0 - (b * 0.8 + c * 0.9) * M.extra6.w; }
    if (M.extra4.x > 0.0) {
      let n = 0.6 * fbm(s.p * 46.0 + k.z * 9.0) + 0.4 * fbm(s.p * 190.0);
      let g = smoothstep(-0.05, 0.11, k.x * M.extra4.x - (0.16 + 0.95 * n));
      a = mix(a, M.extra5.rgb, g); r = mix(r, M.extra5.w, g); s.cc *= 1.0 - g; s.metallic *= 1.0;
    }
    if (M.extra4.y > 0.0) {
      let n = fbm(s.p * 38.0 + 4.0);
      let g = clamp((1.0 - smoothstep(0.12, 0.72, k.y)) * M.extra4.y * (0.45 + 1.1 * n), 0.0, 0.92);
      a = mix(a, M.extra6.rgb, g); r = mix(r, 0.95, g); s.cc *= 1.0 - g; s.metallic *= 1.0 - g;
    }
    if (M.extra4.w > 0.0) {
      var up = s.ng.y; if (dot(s.ng, rd) > 0.0) { up = -up; }
      let n = 0.65 * fbm(s.p * 14.0 + 8.0) + 0.35 * noise3(s.p * 900.0);
      let g = clamp(smoothstep(0.55, 0.98, up) * M.extra4.w * (0.25 + 1.3 * n), 0.0, 0.9);
      a = mix(a, vec3f(0.42, 0.36, 0.28), g); r = mix(r, 0.95, g * 0.8); s.cc *= 1.0 - g; s.metallic *= 1.0 - g;
    }
    s.albedo = clamp(a, vec3f(0.0), vec3f(0.95)); s.rough = clamp(r, 0.02, 1.0);
  }
  return s;'''),
('  let diff = s.albedo * INV_PI * (1.0 - s.metallic) * (1.0 - F0);\n  e.f = diff + spec;',
'''  var diff = s.albedo * INV_PI * (1.0 - s.metallic) * (1.0 - F0);
  if (USE_THIN) { diff *= 1.0 - s.thin; }
  e.f = diff + spec;
  if (USE_METAL && s.metallic > 0.0) {
    // light that hits a second scratch before leaving is lost by the one-bounce formula; put it back
    let q = s.rough * vec4f(-1.0, -0.0275, -0.572, 0.022) + vec4f(1.0, 0.0425, 1.04, -0.04);
    let a4 = min(q.x * q.x, exp2(-9.28 * wo.z)) * q.x + q.y;
    let E = clamp(q.z + q.w, 0.2, 1.0);
    e.f = diff + spec * (1.0 + s.metallic * F0 * (1.0 / E - 1.0)) + 0.0 * a4;
  }'''),
('  // clearcoat: a thin glossy varnish layer (leather, lacquered wood) with its own roughness\n  var pdfCC = 0.0;',
'''  if (USE_COAT && s.cc > 0.0) {
    // varnish: what the glossy top reflects never reaches the wood, and the light crosses the coloured film twice
    let to = sqrt(1.0 - (1.0 - wo.z * wo.z) * 0.4444); let ti = sqrt(1.0 - (1.0 - wi.z * wi.z) * 0.4444);
    let Fo = 0.04 + 0.96 * pow(1.0 - wo.z, 5.0); let Fi = 0.04 + 0.96 * pow(1.0 - wi.z, 5.0);
    e.f *= mix(vec3f(1.0), (1.0 - Fo) * (1.0 - Fi) * pow(max(s.coat, vec3f(1e-3)), vec3f(0.5 / to + 0.5 / ti)), s.cc);
  }
  // clearcoat: a thin glossy varnish layer (leather, lacquered wood) with its own roughness
  var pdfCC = 0.0;'''),
('  e.pdf = (1.0 - pSpec - pCC) * wi.z * INV_PI + pSpec * pdfSpec + pCC * pdfCC;\n  return e;',
'''  var pDiff = 1.0 - pSpec - pCC;
  if (USE_THIN) { pDiff *= 1.0 - s.thin; }
  e.pdf = pDiff * wi.z * INV_PI + pSpec * pdfSpec + pCC * pdfCC;
  return e;'''),
# choosing lights
('// ---------------- photon pass: light from the sky/sun through glass + water onto the sand ----------------',
'''// ---------------- choosing which light to ask (USE_PICK) ----------------
fn portalPdfOne(i: u32, p: vec3f, dir: vec3f) -> f32 {
  let lt = lights[i];
  let nrm = normalize(cross(lt.u.xyz, lt.v.xyz));
  let denom = dot(dir, nrm);
  if (abs(denom) < 1e-6) { return 0.0; }
  let t = dot(lt.p.xyz - p, nrm) / denom;
  if (t <= 0.0) { return 0.0; }
  let q = p + dir * t - lt.p.xyz;
  let uu = dot(q, lt.u.xyz) / dot(lt.u.xyz, lt.u.xyz);
  let vv = dot(q, lt.v.xyz) / dot(lt.v.xyz, lt.v.xyz);
  if (uu < 0.0 || uu > 1.0 || vv < 0.0 || vv > 1.0) { return 0.0; }
  return t * t / (abs(denom) * lt.v.w);
}
fn facing(n: vec3f, d: vec3f) -> f32 { return select(clamp(dot(n, d) * 0.85 + 0.25, 0.03, 1.0), 0.6, dot(n, n) < 0.5); }
fn sunOn(i: u32, p: vec3f, n: vec3f) -> f32 {
  if (P.sun.w <= 0.0 || portalPdfOne(i, p, P.sun.xyz) <= 0.0) { return 0.0; }
  return P.sun.w * select(max(dot(n, P.sun.xyz), 0.0), 0.6, dot(n, n) < 0.5);
}
fn skyOn(i: u32, p: vec3f, n: vec3f) -> f32 {
  let lt = lights[i]; let d = lt.p.xyz + 0.5 * (lt.u.xyz + lt.v.xyz) - p; let d2 = dot(d, d);
  let nrm = normalize(cross(lt.u.xyz, lt.v.xyz)); let dd = d / sqrt(max(d2, 1e-6));
  return P.opt.z * min(lt.v.w * max(abs(dot(nrm, dd)), 0.15) / (d2 + lt.v.w * 0.15), 5.0) * facing(n, dd);
}
// a rough guess of what strategy i brings to p before shadows; it only decides how often that light is asked
fn lightGuess(i: u32, p: vec3f, n: vec3f) -> f32 {
  if (i >= u32(P.lt.x)) { return P.opt.z * 2.0 + P.sun.w * max(dot(n, P.sun.xyz), 0.2); }
  let lt = lights[i]; let ty = i32(lt.p.w);
  if (ty == 4) { return (sunOn(i, p, n) + skyOn(i, p, n)) * lt.L.x; }
  var c = lt.p.xyz; let area = lt.v.w;
  if (ty == 0) { c += 0.5 * (lt.u.xyz + lt.v.xyz); }
  if (ty == 6) { let f = u32(lt.u.w) * 9u; c = vec3f(lightTris[f], lightTris[f + 1u], lightTris[f + 2u]); }
  let d = c - p; let d2 = dot(d, d); let g = lum(lt.L.rgb) * facing(n, d / sqrt(max(d2, 1e-6)));
  if (ty == 2 || ty == 3) { return g / max(d2, 1e-3); }
  return g * area * 0.5 / (d2 + area);
}
fn pickProb(i: u32, p: vec3f, n: vec3f) -> f32 {
  let N = u32(P.lt.x + P.lt.y); var sum = 0.0; var mine = 0.0;
  for (var k = 0u; k < N; k++) { let g = lightGuess(k, p, n); sum += g; if (k == i) { mine = g; } }
  return 0.12 / f32(N) + 0.88 * select(1.0 / f32(N), mine / max(sum, 1e-20), sum > 0.0);
}
struct Pick { i: u32, prob: f32 };
fn pickLight(p: vec3f, n: vec3f) -> Pick {
  let N = u32(P.lt.x + P.lt.y); var g: array<f32, 16>; var sum = 0.0; let M = min(N, 16u);
  for (var k = 0u; k < M; k++) { g[k] = lightGuess(k, p, n); sum += g[k]; }
  let xi = rnd(); var acc = 0.0; var r: Pick; r.i = M - 1u; r.prob = 0.0;
  for (var k = 0u; k < M; k++) {
    let pr = 0.12 / f32(M) + 0.88 * select(1.0 / f32(M), g[k] / max(sum, 1e-20), sum > 0.0);
    acc += pr; r.i = k; r.prob = pr;
    if (xi < acc) { break; }
  }
  return r;
}
// through an opening: part of the time aim by the sky's own brightness (finds the sun), the rest at a point of the opening
fn sunShare(i: u32, p: vec3f, n: vec3f) -> f32 { let a = sunOn(i, p, n); let b = skyOn(i, p, n); return clamp(a / max(a + b, 1e-9), 0.04, 0.85); }
fn openingPdf(i: u32, p: vec3f, n: vec3f, dir: vec3f) -> f32 {
  let pa = portalPdfOne(i, p, dir); if (pa <= 0.0) { return 0.0; }
  let q = sunShare(i, p, n); return q * envPdf(dir) + (1.0 - q) * pa;
}
fn sampleOpening(i: u32, p: vec3f, n: vec3f) -> LightSample {
  var s: LightSample; s.pdf = 0.0; s.delta = false; s.dist = 1e30; let lt = lights[i];
  if (rnd() < sunShare(i, p, n)) { let es = sampleEnv(); s.dir = es.dir; s.L = es.L * lt.L.x; }
  else { s.dir = normalize(lt.p.xyz + lt.u.xyz * rnd() + lt.v.xyz * rnd() - p); s.L = envRadiance(s.dir) * lt.L.x; }
  s.pdf = openingPdf(i, p, n, s.dir);
  return s;
}

// ---------------- photon pass: light from the sky/sun through glass + water onto the sand ----------------'''),
('  let useCaustics = P.misc.w > 0.5;\n\n  for (var bounce',
'''  let useCaustics = P.misc.w > 0.5;
  var prevN = vec3f(0.0);       // USE_PICK: the last surface, so a light found by chance is weighed the same way
  var hazeL = vec4f(0.0);

  for (var bounce'''),
('    let h = traverse(ro, rd, 1e30);\n    if (h.tri < 0) {\n      let Le = envRadiance(rd);',
'''    let h = traverse(ro, rd, 1e30);
    if (USE_HAZE && bounce == 0) {
      // thin air inside the box: one random point along the view, lit by one light, with its real shadow
      let tEnd = select(h.t, 60.0, h.tri < 0); hazeL.w = min(tEnd, 60.0);
      let ia = (P.hz0.xyz - ro) / rd; let ib = (P.hz1.xyz - ro) / rd;
      let lo = min(ia, ib); let hi = max(ia, ib);
      let t0 = max(max(lo.x, lo.y), max(lo.z, 0.0)); let t1 = min(min(hi.x, hi.y), min(hi.z, tEnd));
      if (t1 > t0) {
        let sg = P.opt.y; let th = t0 + (t1 - t0) * rnd(); let x = ro + rd * th;
        var ls: LightSample; var pr = 0.0;
        if (USE_PICK) { let pk = pickLight(x, vec3f(0.0)); pr = pk.prob;
          if (pk.i >= u32(P.lt.x)) { let es = sampleEnv(); ls.dir = es.dir; ls.L = es.L; ls.pdf = es.pdf; ls.dist = 1e30; }
          else if (i32(lights[pk.i].p.w) == 4) { ls = sampleOpening(pk.i, x, vec3f(0.0)); } else { ls = sampleLight(pk.i, x); }
        } else { let N = u32(P.lt.x + P.lt.y); let k = min(u32(rnd() * f32(N)), N - 1u); pr = 1.0 / f32(N);
          if (k < u32(P.lt.x)) { ls = sampleLight(k, x); } else { let es = sampleEnv(); ls.dir = es.dir; ls.L = es.L; ls.pdf = es.pdf; ls.dist = 1e30; }
        }
        if (ls.pdf > 0.0) {
          let tr = shadowTransmittanceTo(x, ls.dir, ls.dist);
          let g = P.hz0.w; let c = dot(ls.dir, rd); let ph = (1.0 - g * g) / (4.0 * PI * pow(max(1.0 + g * g - 2.0 * g * c, 1e-4), 1.5));
          var add = P.hzc.rgb * ls.L * tr * (ph * sg * (t1 - t0) * exp(-sg * (th - t0)) / (ls.pdf * pr));
          let la = lum(add); if (la > P.lt.w) { add *= P.lt.w / la; }
          if (!isBad(la)) { hazeL = vec4f(add, hazeL.w); }
        }
        tp *= exp(-sg * (t1 - t0));
      }
    }
    if (h.tri < 0) {
      let Le = envRadiance(rd);'''),
('        if (P.lt.y > 0.5) { pe = envPdf(rd) * pdfSel; }\n',
'''        if (USE_PICK) {
          if (P.lt.y > 0.5) { pe = envPdf(rd) * pickProb(u32(P.lt.x), ro, prevN); }
          else { for (var i = 0u; i < u32(P.lt.x); i++) { if (i32(lights[i].p.w) == 4) { let q = openingPdf(i, ro, prevN, rd); if (q > 0.0) { pe = q * pickProb(i, ro, prevN); break; } } } }
        }
        else if (P.lt.y > 0.5) { pe = envPdf(rd) * pdfSel; }
'''),
('        let pl = lightPdfArea(u32(lix - 1.0), h.t, dot(s.ng, rd)) * pdfSel;\n',
'''        var pl = lightPdfArea(u32(lix - 1.0), h.t, dot(s.ng, rd)) * pdfSel;
        if (USE_PICK) { pl = lightPdfArea(u32(lix - 1.0), h.t, dot(s.ng, rd)) * pickProb(u32(lix - 1.0), ro, prevN); }
'''),
('''      if (nStrat > 0.5) {
        let pdfSel = 1.0 / nStrat;
        let k = min(u32(rnd() * nStrat), u32(nStrat) - 1u);
''','''      if (USE_PICK || USE_THIN) { prevN = select(n, vec3f(0.0), s.thin > 0.0); }
      if (nStrat > 0.5) {
        var pdfSel = 1.0 / nStrat;
        var k = 0u;
        let from = offsetRay(s.p, s.ng, s.ng);
        if (USE_PICK) { let pk = pickLight(from, prevN); k = pk.i; pdfSel = pk.prob; }
        else { k = min(u32(rnd() * nStrat), u32(nStrat) - 1u); }
'''),
('''        if (k < u32(P.lt.x)) {
          let ls = sampleLight(k, s.p);
''','''        if (USE_PICK && k < u32(P.lt.x) && i32(lights[k].p.w) == 4) {
          let ls = sampleOpening(k, from, prevN);
          ldir = ls.dir; lL = ls.L; lpdf = ls.pdf;
        } else if (k < u32(P.lt.x)) {
          let ls = sampleLight(k, s.p);
'''),
('''              L += tp * lL * tr * ev.f * wiEL.z / pl * w;
            }
          }
        }
''','''              L += tp * lL * tr * ev.f * wiEL.z / pl * w;
            }
          }
        }
        if (USE_THIN && s.thin > 0.0 && lpdf > 0.0 && wiEL.z < 0.0 && dot(ldir, s.ng) < 0.0) {
          // the light is behind it: some comes through, softened and coloured by the leaf, cloth or wood
          let tr = shadowTransmittanceTo(offsetRay(s.p, s.ng, ldir), ldir, ldist);
          if (max(tr.x, max(tr.y, tr.z)) > 0.0) {
            let pl = lpdf * pdfSel; let pb = (1.0 - pSpec - pCC) * s.thin * -wiEL.z * INV_PI;
            var w = 1.0; if (!delta) { w = pl * pl / (pl * pl + pb * pb); }
            L += tp * lL * tr * s.albedo * (s.thin * INV_PI * -wiEL.z / pl * w);
          }
        }
'''),
('''      } else {
        wiL = cosineHemisphere(rnd(), rnd());
      }
      if (wiL.z <= 0.0) { break; }
''','''      } else {
        wiL = cosineHemisphere(rnd(), rnd());
        if (USE_THIN && s.thin > 0.0 && rnd() < s.thin) {
          let wt = B * vec3f(wiL.x, wiL.y, -wiL.z);
          if (dot(wt, s.ng) >= 0.0) { break; }
          let pd = 1.0 - pSpec - pCC;
          tp *= s.albedo / pd; lastPdf = max(pd * s.thin * wiL.z * INV_PI, 1e-6);
          specular = false; ro = offsetRay(s.p, s.ng, wt); rd = wt;
          if (f32(bounce) >= P.lt.z) { let q = clamp(max(tp.x, max(tp.y, tp.z)), 0.05, 0.95); if (rnd() > q) { break; } tp /= q; }
          continue;
        }
      }
      if (wiL.z <= 0.0) { break; }
'''),
('''  let li = lum(indirect);
  if (li > P.lt.w * 0.25) { L = Ldirect + indirect * (P.lt.w * 0.25 / li); }
''','''  let li = lum(indirect);
  if (P.opt.x > 0.0) { if (li > P.opt.x) { L = Ldirect + indirect * (P.opt.x / li); } }
  else if (li > P.lt.w * 0.25) { L = Ldirect + indirect * (P.lt.w * 0.25 / li); }
'''),
('''  gbuf[pix * 2u + 1u] = vec4f(gn.xyz + gNormal, 1.0);
}''','''  gbuf[pix * 2u + 1u] = vec4f(gn.xyz + gNormal, 1.0);
  if (USE_HAZE) { let q = W * H * 2u + pix; gbuf[q] = gbuf[q] + hazeL; }   // kept apart: haze has no surface detail, so it is cleaned on its own
}'''),
])
# ---------- corner values ----------
sub('src/mesh.js',[("nrm[o + 2] = n[vi * 3 + 2]; nrm[o + 3] = 0;","nrm[o + 2] = n[vi * 3 + 2]; nrm[o + 3] = mesh.aux ? mesh.aux[vi] : 0;")])
sub('src/gltf.js',[("        if (!nrm) computeNormals(mesh);\n        meshes.push(","        if (!nrm) computeNormals(mesh);\n        // corner values (wear, openness, piece number) packed in one float, only for files that say they carry them\n        if (json.asset?.extras?.hbCorner && prim.attributes.COLOR_0 !== undefined) { const c = accessor(prim.attributes.COLOR_0), k = c.length / n; mesh.aux = new Float32Array(n); for (let i = 0; i < n; i++) mesh.aux[i] = Math.round(c[i * k] * 255) + Math.round(c[i * k + 1] * 255) * 256 + Math.round(c[i * k + 2] * 255) * 65536; }\n        meshes.push(")])
sub('src/scene.js',[
("  const MAT_FLOATS = 28;","  const MAT_FLOATS = 44;"),
("    out.set([m.sheen ?? 0, m.sheenTint ?? 0.5, m.clearcoat ?? 0, m.clearcoatRoughness ?? 0.15], o + 24);\n",
"""    out.set([m.sheen ?? 0, m.sheenTint ?? 0.5, m.clearcoat ?? 0, m.clearcoatRoughness ?? 0.15], o + 24);
    // optional pieces (0 = off): see-through share, varnish colour, wear on edges, dirt in gaps, piece-to-piece variation, dust, soft patches
    const ct = m.clearcoatTint || [1, 1, 1], wc = m.wearColor || [0.6, 0.5, 0.4], dc = m.dirtColor || [0.05, 0.04, 0.03];
    out.set([m.thin ?? 0, ct[0], ct[1], ct[2]], o + 28);
    out.set([m.wear ?? 0, m.dirt ?? 0, m.vary ?? 0, m.dust ?? 0], o + 32);
    out.set([wc[0], wc[1], wc[2], m.wearRoughness ?? 0.7], o + 36);
    out.set([dc[0], dc[1], dc[2], m.patches ?? 0], o + 40);
"""),
("uv: prim.mesh.uv, idx: prim.mesh.idx };","uv: prim.mesh.uv, idx: prim.mesh.idx, aux: prim.mesh.aux };"),
("  return { update, updateFrameObjects, advance,","""  // which optional pieces this scene asks for; anything not asked for is compiled out of the tracer
  const has = (...k) => matList.some((m) => k.some((x) => Array.isArray(m[x]) ? m[x].some((v) => v !== 1) : m[x] > 0));
  const look = scene.look || null;
  const pieces = { USE_PICK: !!look?.lightPick, USE_HAZE: !!look?.haze, USE_METAL: !!look?.roughMetal, USE_THIN: has('thin'), USE_COAT: has('clearcoatTint'), USE_WEAR: has('wear', 'dirt', 'vary', 'dust', 'patches') };
  return { look, pieces, sun: look ? findSun(env) : null, update, updateFrameObjects, advance,"""),
])
s=open('src/scene.js',encoding='utf8').read(); m=re.search(r"import \{([^}]*)\} from './hdr.js';",s); assert m; s=s.replace(m.group(0),"import {%s, findSun } from './hdr.js';"%m.group(1).rstrip()); open('src/scene.js','w',encoding='utf8',newline='').write(s)
s=open('src/hdr.js',encoding='utf8',newline='').read(); s+='''
// where the sun is in a sky picture and how strong it is: direction before rotation, light on a surface facing it, mean brightness of the rest of the sky
export function findSun(env) {
  const { width: W, height: H, data: d } = env; let best = 0, bx = 0, by = 0;
  const lum = (o) => 0.2126 * d[o] + 0.7152 * d[o + 1] + 0.0722 * d[o + 2];
  for (let i = 0; i < W * H; i++) { const l = lum(i * 4); if (l > best) { best = l; bx = i % W; by = (i / W) | 0; } }
  let E = 0, sky = 0, om = 0;
  for (let y = 0; y < H / 2; y++) { const w = 2 * Math.PI * Math.PI / (W * H) * Math.sin(Math.PI * (y + 0.5) / H); for (let x = 0; x < W; x++) { const l = lum((y * W + x) * 4); if (l > best * 0.1) E += l * w; else { sky += l * w; om += w; } } }
  sky /= Math.max(om, 1e-9);
  return { u: (bx + 0.5) / W, v: (by + 0.5) / H, irradiance: best > sky * 200 ? E : 0, sky };
}
'''; open('src/hdr.js','w',encoding='utf8',newline='').write(s)
# ---------- the renderer ----------
sub('src/render.js',[
("  const tracePipe = device.createComputePipeline(","  let tracePipe = device.createComputePipeline("),
("  const gbuf = mk(npix * 32, GPUBufferUsage.STORAGE","  let gbuf = mk(npix * 32, GPUBufferUsage.STORAGE"),
("  const paramBuf = mk(192, ","  const paramBuf = mk(288, "),
("  R.setScene = (S) => {\n    R.scene = S;\n","""  R.setScene = (S) => {
    R.scene = S;
    // optional pieces: a second build of the tracer with only what this scene asks for
    const want = Object.entries(S.pieces || {}).filter(([, v]) => v).map(([k]) => k);
    if (want.length) tracePipe = device.createComputePipeline({ layout: traceLayout, compute: { module: tracerMod, entryPoint: 'trace', constants: Object.fromEntries(want.map((k) => [k, 1])) } });
    if (S.pieces?.USE_HAZE && gbuf.size < npix * 48) { gbuf.destroy(); gbuf = mk(npix * 48, GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_DST | GPUBufferUsage.COPY_SRC, 'gbuf+haze'); }
"""),
("    device.queue.writeBuffer(gbuf, 0, new Float32Array(npix * 8));","    device.queue.writeBuffer(gbuf, 0, new Float32Array(gbuf.size / 4));"),
("    const f = new Float32Array(48);\n","    const f = new Float32Array(72);\n"),
("    device.queue.writeBuffer(paramBuf, 0, f);\n  };","""    if (S.look) {
      const L = S.look, hz = L.haze || null, inten = S.environment.intensity ?? 1, rot = (S.environment.rotation ?? 0) * Math.PI / 180;
      const ph = (S.sun.u - 0.5) * 2 * Math.PI - rot, th = S.sun.v * Math.PI, st = Math.sin(th);
      f.set([S.render.clampIndirect ?? 0, hz ? (hz.density ?? 0.02) : 0, S.sun.sky * inten, 0], 48);
      f.set([Math.cos(ph) * st, Math.cos(th), Math.sin(ph) * st, S.sun.irradiance * inten], 52);
      const b = hz?.box || [[-1e3, -1e3, -1e3], [1e3, 1e3, 1e3]], c = hz?.color || [1, 1, 1];
      f.set([...b[0], hz?.forward ?? 0.6], 56); f.set([...b[1], 0], 60); f.set([...c, 0], 64);
    }
    device.queue.writeBuffer(paramBuf, 0, f);
  };"""),
])
print('patched')
