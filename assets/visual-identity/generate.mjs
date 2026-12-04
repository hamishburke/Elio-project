// Generates the Elio visual identity assets.
//
// The figure is a set of "accretion rings": each closed contour is derived from
// the one before it plus a small, smooth, seeded perturbation. Nothing is redrawn
// from scratch, so early irregularities propagate outward (path dependence), the
// whole history stays visible (preserved development), and the outermost contour
// (the present state) is marked in the single accent colour.
//
// Usage (from repository root):  node assets/visual-identity/generate.mjs
// Requires Node and Playwright with Chromium (resolvable via NODE_PATH if installed
// globally: NODE_PATH=$(npm root -g) node ...). Fonts load from Google Fonts.

import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const OUT = dirname(fileURLToPath(import.meta.url));

const C = {
  paper: '#EEEAE2',
  ink: '#1D2024',
  inkSoft: '#5B5E62',
  accent: '#B0452C',
};

// Small deterministic PRNG (mulberry32) so the figure is reproducible.
function rng(seed) {
  return () => {
    seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Build successive contours. Each ring = previous ring + growth * (1 + smooth noise).
// Because the multiplier stays positive, rings never cross.
function accretion({ seed, rings, r0, growth, amp, samples = 900 }) {
  const rand = rng(seed);
  const harmonic = (k) => ({ a: (rand() - 0.5) * 2 / k ** 1.1, p: rand() * Math.PI * 2 });
  let r = new Float64Array(samples);
  // Initial state: a slightly irregular seed shape.
  const h0 = [2, 3, 4, 5].map((k) => ({ k, ...harmonic(k) }));
  for (let i = 0; i < samples; i++) {
    const th = (i / samples) * Math.PI * 2;
    r[i] = r0 * (1 + 0.12 * h0.reduce((s, h) => s + h.a * Math.cos(h.k * th + h.p), 0));
  }
  const out = [Float64Array.from(r)];
  for (let n = 1; n < rings; n++) {
    const g = growth(n, rand);
    const hs = [1, 2, 3, 4, 5, 7].map((k) => ({ k, ...harmonic(k) }));
    const next = new Float64Array(samples);
    for (let i = 0; i < samples; i++) {
      const th = (i / samples) * Math.PI * 2;
      const noise = hs.reduce((s, h) => s + h.a * Math.cos(h.k * th + h.p), 0);
      next[i] = r[i] + g * Math.max(0.15, 1 + amp * noise);
    }
    r = next;
    out.push(Float64Array.from(r));
  }
  return out;
}

function pathFor(radii, cx, cy, rot = 0) {
  const n = radii.length;
  let d = '';
  for (let i = 0; i < n; i++) {
    const th = (i / n) * Math.PI * 2 + rot;
    const x = cx + radii[i] * Math.cos(th);
    const y = cy + radii[i] * Math.sin(th);
    d += (i ? 'L' : 'M') + x.toFixed(2) + ' ' + y.toFixed(2);
  }
  return d + 'Z';
}

function scaleTo(rings, target) {
  const max = Math.max(...rings.at(-1));
  return rings.map((r) => r.map((v) => (v * target) / max));
}

// Growth schedule: bursts of activity (tight rings) separated by quieter,
// wider intervals - continuity across periods of inactivity.
const episodic = (n, rand) => (n % 7 === 0 ? 2.6 + rand() * 1.2 : 0.75 + rand() * 0.5);
// The present state is drawn one ordinary step beyond the last recorded one.
const withPresent = (f, last) => (n, rand) => (n === last ? 0.95 : f(n, rand));

function ringsSvg(rings, cx, cy, { stroke, hist, nowStroke, rot = -Math.PI / 2 }) {
  const parts = [];
  rings.forEach((r, i) => {
    const last = i === rings.length - 1;
    // Older states fade only slightly: history is kept, not erased.
    const op = last ? 1 : 0.38 + 0.5 * (i / (rings.length - 1));
    parts.push(
      `<path d="${pathFor(r, cx, cy, rot)}" fill="none" stroke="${last ? C.accent : C.ink}" ` +
      `stroke-width="${last ? nowStroke : (i % 7 === 0 ? hist * 1.6 : hist)}" stroke-opacity="${op.toFixed(3)}" stroke-linejoin="round"/>`
    );
  });
  return parts.join('\n');
}

const FONTS = `<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300;1,6..72,400&display=block" rel="stylesheet">`;

// ---------- Social preview (1280 x 640) ----------
function social() {
  const W = 1280, H = 640;
  const cx = 958, cy = 312;
  const rings = scaleTo(accretion({ seed: 41, rings: 36, r0: 6, growth: withPresent(episodic, 35), amp: 0.85 }), 236);
  const rot = -Math.PI / 2;
  // Annotation anchors: innermost contour (t0) and outermost (present).
  const at = (r, deg) => {
    const n = r.length, i = Math.round(((((deg * Math.PI) / 180) - rot) / (2 * Math.PI)) * n + n) % n;
    const th = (i / n) * Math.PI * 2 + rot;
    return [cx + r[i] * Math.cos(th), cy + r[i] * Math.sin(th)];
  };
  const [ix, iy] = at(rings[0], 205);
  const tx = cx - 300, ty = iy - 70;
  const [ox, oy] = at(rings.at(-1), -38);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<rect width="${W}" height="${H}" fill="${C.paper}"/>
${ringsSvg(rings, cx, cy, { hist: 1.05, nowStroke: 2.6, rot })}
<g stroke="${C.inkSoft}" stroke-width="1" fill="none">
  <path d="M${ix.toFixed(1)} ${iy.toFixed(1)} L${(ix - 70).toFixed(1)} ${ty.toFixed(1)} L${tx.toFixed(1)} ${ty.toFixed(1)}"/>
  <path d="M${ox.toFixed(1)} ${oy.toFixed(1)} L${(ox + 34).toFixed(1)} ${(oy - 46).toFixed(1)} L${(ox + 66).toFixed(1)} ${(oy - 46).toFixed(1)}"/>
</g>
<circle cx="${ix.toFixed(1)}" cy="${iy.toFixed(1)}" r="3" fill="${C.ink}"/>
<circle cx="${ox.toFixed(1)}" cy="${oy.toFixed(1)}" r="3.5" fill="${C.accent}"/>
<g font-family="IBM Plex Mono" font-size="15" fill="${C.inkSoft}">
  <text x="${(tx - 8).toFixed(1)}" y="${(ty + 5).toFixed(1)}" text-anchor="end">t₀</text>
  <text x="${(ox + 72).toFixed(1)}" y="${(oy - 41).toFixed(1)}">now</text>
</g>
</svg>`;
  const html = `<!doctype html><html><head><meta charset="utf-8">${FONTS}<style>
html,body{margin:0;background:${C.paper}}
.f{position:relative;width:${W}px;height:${H}px;overflow:hidden}
.f>svg{position:absolute;inset:0}
.t{position:absolute;left:84px;top:0;height:${H}px;width:560px;display:flex;flex-direction:column;justify-content:center;color:${C.ink}}
.k{font:500 15px/1 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:${C.inkSoft};margin-bottom:40px}
.k b{color:${C.accent};font-weight:500}
h1{font:300 168px/0.86 'Newsreader';font-variation-settings:'opsz' 72;letter-spacing:-.035em;margin:0 0 0 -8px}
.s{font:italic 300 34px/1.22 'Newsreader';font-variation-settings:'opsz' 36;margin:34px 0 0;white-space:nowrap}
hr{border:0;border-top:1px solid ${C.ink};opacity:.35;width:64px;margin:38px 0 26px}
.l{font:400 16px/1.7 'IBM Plex Mono';color:${C.inkSoft};letter-spacing:.02em}
.cap{position:absolute;left:84px;bottom:46px;font:400 13px/1 'IBM Plex Mono';color:${C.inkSoft};letter-spacing:.04em;opacity:.85}
</style></head><body><div class="f">${svg}
<div class="t">
  <div class="k"><b>&#9632;</b>&ensp;A long-term research project</div>
  <h1>Elio</h1>
  <p class="s">Investigating persistent artificial agency</p>
  <hr>
  <div class="l">identity · memory · belief · value<br>motivation · development over time</div>
</div>
</div></body></html>`;
  return { W, H, svg, html };
}

// ---------- Avatar (1024 x 1024) ----------
function avatar() {
  const S = 1024, c = S / 2;
  // Fewer, heavier rings so the mark survives being shown at 40 px and
  // cropped to a circle. Outer contour stays well inside the crop circle.
  const rings = scaleTo(accretion({ seed: 41, rings: 13, r0: 12, growth: withPresent((n, rand) => (n % 5 === 0 ? 2.4 : 0.9 + rand() * 0.4), 12), amp: 0.8 }), 392);
  // Re-centre on the visual centroid of the outer contour.
  const outer = rings.at(-1), n = outer.length, rot = -Math.PI / 2;
  let mx = 0, my = 0;
  outer.forEach((r, i) => { const th = (i / n) * 2 * Math.PI + rot; mx += r * Math.cos(th); my += r * Math.sin(th); });
  mx /= n; my /= n;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${S}" height="${S}" viewBox="0 0 ${S} ${S}">
<rect width="${S}" height="${S}" fill="${C.paper}"/>
${ringsSvg(rings, c - mx, c - my, { hist: 8, nowStroke: 19, rot })}
<circle cx="${(c - mx).toFixed(1)}" cy="${(c - my).toFixed(1)}" r="17" fill="${C.ink}"/>
</svg>`;
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0}</style></head><body>${svg}</body></html>`;
  return { W: S, H: S, svg, html };
}

const browser = await chromium.launch();
for (const [name, a] of [['social-preview', social()], ['avatar', avatar()]]) {
  if (name === 'avatar') writeFileSync(join(OUT, `${name}.svg`), a.svg);
  const page = await browser.newPage({ viewport: { width: a.W, height: a.H }, deviceScaleFactor: 1 });
  await page.setContent(a.html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: join(OUT, `${name}.png`), clip: { x: 0, y: 0, width: a.W, height: a.H } });
  await page.close();
}
await browser.close();
console.log('wrote', OUT);
