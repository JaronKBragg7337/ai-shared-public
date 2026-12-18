#!/usr/bin/env node
// Vision pass over an existing run:  node tools/playtester/review.mjs state/playtest/<run>   (adds "Vision notes" to its REPORT.md)
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { cliReview, visionNotes } from './lib/vision.mjs';

const dir = resolve(process.argv[2] || '.');
const rp = join(dir, 'REPORT.md'), report = readFileSync(rp, 'utf8');
const folders = readdirSync(dir, { withFileTypes: true }).filter(d => d.isDirectory() && d.name.startsWith('shots-'));
const title = report.split('\n')[0];
const target = /kingdom/i.test(title) || folders.some(d => d.name === 'shots-kingdom') ? 'kingdom'
  : /world\s*2/i.test(title) ? 'world2' : 'cosmos';
const items = [];
for (const { name } of folders) {
  const folder = join(dir, name), manifest = join(folder, 'manifest.json');
  // Metadata only. Never read an arbitrary path supplied by the manifest.
  const entries = existsSync(manifest) ? JSON.parse(readFileSync(manifest, 'utf8')) : [];
  const meta = new Map(entries.map(entry => [entry.rel, entry]));
  for (const file of readdirSync(folder, { withFileTypes: true })) {
    if (!file.isFile() || !/\.(?:jpe?g|png)$/i.test(file.name)) continue;
    const rel = name + '/' + file.name, entry = meta.get(rel);
    const m = file.name.match(/^\d+-([^-]+)-(.*)\.[^.]+$/);
    items.push({ path: join(folder, file.name), rel, device: name.slice(6),
      phase: entry?.phase || m?.[1] || '?', ctx: entry?.ctx || m?.[2].replace(/-/g, ' ') || file.name,
      motion: entry?.motion ?? /^\d+-motion-/i.test(file.name), frameCount: entry?.frameCount,
      whatToLookFor: entry?.whatToLookFor, skipVision: entry?.skipVision, problem: /PROBLEM/.test(file.name) });
  }
}
const max = Number(process.argv[3] || 36);
if (!Number.isInteger(max) || max < 1) throw new Error('Expected a positive image limit');
const result = await cliReview({ items, dir, target, max });
if (!result.n) throw new Error('No usable image reviews. Existing report left unchanged.');
const prior = report.replace(/(?:^|\r?\n)## Vision notes\b[\s\S]*?(?=\r?\n## |$)/, '')
  .replace('Skipped: no key.', 'See Vision notes for the later review.');
writeFileSync(rp, prior.trimEnd() + '\n\n' + visionNotes(items, result).join('\n'));
console.log(`vision notes added to ${rp}`);
