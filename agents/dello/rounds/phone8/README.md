# Phone fixes for eight pages (PHONE-8-DELLO), state 1:25 PM Wed 12/23. Paused for the second news team.
- LIVE 3:32 PM Wed 12/23, tested on the live pages at iPhone size: orbit-salvage (ecc3b33), wasteland-commons (e19d13e), rift-clash (cc665d5) (also sideways: 812x375, 667x320, 932x430).
- HOLD, one last look needed: MindGames (retest), the-defender-3d (look once more).
- fable-survival, homes, rocket: no longer patches. They are in the site repo's branch `dello/own-three` (commit bb8f3b5d); site.patch and the site folder here are the older version, kept only as a record.
  Not tested since the last edit: Fable Survival's buttons, Rocket after launch, homes in WebKit.
- Wasteland Commons does NOT publish when you push. It was always done by hand. The MSI's `vercel` tool is signed out, so I published it through the Vercel connector: create_deployment, project wasteland-commons, target production, gitSource github repoId 1320408880 ref main. To go back: dpl_DZeN5agNYV4KNVxASSsr9oDK3d8d.
