// Build the review patch with the existing match service, never the standalone client.
import {pages} from '../rooms-worker/build-pages.mjs'
import {resolve, join, dirname} from 'node:path'
import {fileURLToPath} from 'node:url'
import {execFileSync} from 'node:child_process'
import {copyFileSync, readFileSync} from 'node:fs'
import assert from 'node:assert/strict'

const here = dirname(fileURLToPath(import.meta.url))
const games = [['prism-court','prism-court'],['tidemark','tidemark-72']]
const target = resolve(here,'patch')
const host = process.argv[2]
assert(host, 'Supply the active rooms origin.')
for (const [folder] of games) {
 const cwd = resolve(here,'..',folder)
 execFileSync(process.execPath,['build.mjs'],{cwd, stdio:'inherit'})
}
await pages(target,host)
for (const [folder,slug] of games) {
 const source = resolve(here,'..',folder,'public')
 const dest = join(target,'games',slug)
 for(const file of ['style.css','credits.txt'])copyFileSync(join(source,file),join(dest,file))
 const html=readFileSync(join(dest,'index.html'),'utf8')
 for(const term of ['id="makers"', 'Jaron K. Bragg','Heartbeat Observatory LLC','Fort Wayne, Indiana',
                    'https://heartbeatobservatory.com/', 'Built by','Codex','Claude','Poly Haven',
                    'MIT','SIL OFL','hb:no-phone','hb:no-editor',host])
  assert(html.includes(term),slug+' missing '+term)
 const js=readFileSync(join(dest,'game.js'),'utf8')
 assert(js.includes('studioLink') && js.includes('creditRoll') && js.includes('match-host'))
 assert(!js.includes('window.testing'))
 assert(!js.includes('window.sampleEnd'))
}
