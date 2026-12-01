# MSI disk map - personal folders, programs, ProgramData

Mapped Mon 11/30/2026, mid-morning, by Claude Code (Opus 5.5) subagent. Read-only: nothing was deleted, moved, stopped or started.
C: had about 111 GB free (119.5 billion bytes) while mapping. Sizes are what is really on this disk unless noted.

**Short version:** the personal folders hold almost nothing safe to remove (about 4 GB of old installers). The big candidates in
this area are four programs nobody seems to use any more (old Unreal 5.6, old Unity, Docker, old Photoshop 2025): about 54 GB together.
Each one needs a single check first, and each is removed through its own uninstaller, never by deleting the folder. The news render
does not use any of them. It uses Unreal 5.8 and its NecklaceFilm project, and both stay.

## Categories
- **KEEP**: a product, the only copy, an archive, personal files, live system data, or a tool in use
- **CLEAN**: leftover from making something. Safe to delete because the finished thing exists elsewhere or it rebuilds itself (proof given)
- **ASK-OWNER-SEAT**: belongs to someone's lane (Sapling = Kimi, creatures = Fable). Report only, never delete
- **NOT SURE**: the "settle it" column says what one check would decide it

None of the items in this area belong to the Sapling or creature lanes, so nothing here is ASK-OWNER-SEAT.

## Table (biggest first; items over ~300 MB)

| # | Path | Size | Last changed | What it is, plainly | Category | Evidence / settle it |
|---|---|---|---|---|---|---|
| 1 | C:\Program Files\Epic Games\UE_5.8 | 78.1 GB | 11/30/2026 4:06 AM | Unreal Engine 5.8, the program the nightly news show renders with | KEEP | `projects/news-show/pipeline/run_rendered_news.ps1` launches UE_5.8 with `C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject`, which is set to 5.8. Its `Engine\Intermediate\Build` (9.6 GB) came with the install (dated 9/27, the install day), so it is part of the program and not leftover. |
| 2 | C:\Program Files\Epic Games\UE_5.6 | 25.8 GB | 7/25/2026 | The older Unreal Engine 5.6.1 | NOT SURE (leaning safe) | **Correction to the 9:15 AM timeline line saying no project uses it:** two things still do. One is `C:\Users\lilli\TesseraUE` (a 70 MB test project, 7/25). The other is the Tessera world kit's Unreal adapter, which says "Verified against Unreal Engine 5.6.1" (`C:\Users\lilli\tessera-worldkit\adapters\unreal\tessera_unreal.py`). No script, scheduled task or news file mentions UE_5.6. **Settle it:** whoever runs Tessera says re-checking on 5.8 is fine. Then remove it in the Epic Games Launcher (Library > 5.6 > Uninstall), not by deleting the folder. Reinstalling later is a free 26 GB download. |
| 3 | C:\Program Files\Unity\Hub\Editor\6000.4.11f1 | 12.5 GB | 6/14/2026 | Unity game engine, the newer of two copies | KEEP | It is the newer Unity. The Tessera Unity adapter's test project uses it (`tessera-worldkit\adapters\unity\verify-project`, last 7/25; a copy in accumulation-sort 10/14). If only one Unity stays, keep this one. |
| 4 | C:\Program Files\Unity 6000.4.9f1 | 11.6 GB | 5/20/2026 | Unity game engine, the older copy | NOT SURE | Its only project is `C:\Users\lilli\UnityProjects\HeartbeatSimWorldUnity` (0.19 GB, a June test, mostly cache). That project can open in the newer 6000.4.11f1, because both versions are in the same 6000.4 line. No tool or script points at this copy. **Settle it:** the games lead confirms HeartbeatSimWorldUnity is finished or fine on the newer Unity. Then uninstall it in Unity Hub (Installs > ... > Uninstall). |
| 5 | C:\Program Files\Docker + C:\Users\lilli\AppData\Local\Docker\wsl\disk\docker_data.vhdx | 3.9 GB + 7.2 GB = 11.1 GB | program 7/12/2026, data 7/29/2026 | Docker Desktop, a tool for running apps inside sealed boxes, plus its data disk | NOT SURE | The Docker service is stopped and set to Manual. Its auto-start was turned off on 10/7 (handoff 2026-10-07-evening). No tool, scheduled task or doc in AI-Shared uses it. The data disk was last written 7/29, so it may still hold data from whatever ran in it in July. **Settle it:** find what was run in Docker in July (search July transcripts for "docker"). If nothing important, uninstall Docker Desktop from Windows Settings > Apps, which frees about 11 GB. (The data disk sits in AppData, so whoever maps AppData will see it too.) |
| 6 | C:\Program Files (x86)\Microsoft (Edge, EdgeCore, EdgeWebView, Copilot) | 10.3 GB | 11/26/2026 | Microsoft Edge browser, the web view other apps use, and the Copilot app | KEEP | Windows manages these. Edge keeps one older version folder (158.0.4370.33) next to the new one (.45) for a short while and removes it on its own. |
| 7 | C:\Users\lilli\Downloads\My Laptop-20260607T213713Z-3-001 ... -005.zip (5 parts) | 9.0 GB | 6/7/2026 | A 5-part download of a Google Drive folder called "My Laptop" (Google Drive's name for a computer backup) | KEEP (personal) | Personal files are always kept, and this may be the only copy on this machine. Note for Jaron/his partner only: if "My Laptop" still exists in Google Drive (drive.google.com > Computers), these zips are a second copy. Only they can decide that. |
| 8 | C:\Program Files\Autodesk (Maya2026 4.6, AdODIS 2.3, Bifrost 1.3, MayaUSD 1.0, Arnold 0.7, Flow 0.6, Genuine Service 0.3) | 11.1 GB | Maya 7/2025; AdODIS 11/23/2026 | Maya 3D modelling and its add-ons; AdODIS is Autodesk's installer helper | KEEP | 3D class tools (the Downloads folder holds the 3D-class work they go with). AdODIS is needed to update or uninstall Autodesk apps. |
| 9 | C:\Program Files\Adobe\Adobe Photoshop 2026 | 5.3 GB | 4/29/2026 | Photoshop, current version | KEEP | Tool in use (installed 4/29/2026). |
| 10 | C:\Program Files\Adobe\Adobe Substance 3D Painter | 4.8 GB | 4/26/2026 | Texture-painting app for 3D models | KEEP | 3D class tool (CrateForSubstance work is in Downloads). |
| 11 | C:\Program Files\Adobe\Adobe Photoshop 2025 | 4.7 GB | 4/29/2026 | An older Photoshop kept next to the 2026 one | NOT SURE | Both are installed (2025 = 26.11.5, 2026 = 27.6.0). The Adobe app keeps old versions unless you tell it not to. **Settle it:** ask his partner (or whoever uses Photoshop) whether a class still needs 2025. If not, uninstall it through the Creative Cloud app. |
| 12 | C:\Program Files\Microsoft Office | 5.5 GB | 11/29/2026 | Word, Excel and the rest | KEEP | Tool in use, updated 11/29. |
| 13 | C:\Program Files\Common Files (Adobe 3.3 GB) | 3.5 GB | 10/19/2026 | Shared parts the Adobe apps need | KEEP | Needed by Photoshop, Illustrator and Substance. |
| 14 | C:\Program Files (x86)\Microsoft Visual Studio + Windows Kits + C:\ProgramData\Microsoft\VisualStudio + C:\ProgramData\Package Cache | 3.5 + 1.7 + 1.2 + 0.9 GB = 7.3 GB | 6/5/2026 (Package Cache 11/22) | Microsoft's C++ build tools and their installer cache | KEEP | Unreal needs these to build code (projects with code, plugins). The Package Cache is needed to repair or uninstall them. |
| 15 | C:\Program Files\Adobe\Adobe Illustrator 2026 | 3.1 GB | 4/26/2026 | Illustrator drawing app | KEEP | Tool. |
| 16 | C:\ProgramData\Adobe | 2.3 GB | 10/19/2026 | Adobe's shared data and installer files | KEEP | Managed by Creative Cloud. |
| 17 | C:\Program Files (x86)\Epic Games (Launcher 1.2, Online Services 0.9) | 2.0 GB | 10/5/2026 | The Epic Games Launcher that installs and manages Unreal | KEEP | Needed to update Unreal 5.8 (and to uninstall 5.6 properly). |
| 18 | C:\Users\lilli\Videos\Recording 2026-06-10 011819.mp4 and \Screen Recordings\Screen Recording 2026-06-10 011814.mp4 | 0.6 GB each (1.2 GB) | 6/10/2026 | Two screen recordings with the exact same byte size (605,057,844). Almost surely the same recording saved twice. A 112 MB pair from the same night matches the same way. | KEEP (personal) | Personal. Only the owner should decide whether to drop one copy of each pair (would free 0.7 GB). |
| 19 | C:\Program Files\Google (Chrome 1.0, Drive 0.8) | 1.8 GB | 11/23/2026 | Chrome and Google Drive for desktop | KEEP | Tools in use. |
| 20 | C:\Program Files\SteelSeries | 1.2 GB | 7/29/2026 | SteelSeries GG, the software for SteelSeries keyboard/headset gear | KEEP | Hardware tool (installed, 115.0.0). |
| 21 | C:\Program Files (x86)\MSI\MSI Center | 1.2 GB | 11/30/2026 | MSI's own control app (fans, power, updates) | KEEP | Live system tool. |
| 22 | C:\ProgramData\Epic\EpicGamesLauncher\Data\Update | 1.1 GB | 10/8/2026 | Files the Epic Launcher downloaded to update itself | NOT SURE (small) | The launcher is at 20.3.3. These files may be a pending update. **Settle it:** open the Epic Launcher once; it applies or clears its own update files. Do not delete them by hand. |
| 23 | C:\Users\lilli\Documents (Unreal Projects 0.73 GB, ModKit_UE 0.14, ModKitAuditV12 0.13, kimi, Codex) | 1.0 GB | 9/22/2026 | Small Unreal test projects (CurtisAILab, Greyline, GrokMCPTest, ModKitDemo), all on 5.8 | KEEP | CurtisAILab is a git copy of github.com/JaronKBragg7337/SpaceYouLand. Its rebuildable cache (Intermediate + Saved) is only 0.17 GB, so it is not worth touching. |
| 24 | C:\Program Files\Blender Foundation, dotnet, WSL, NVIDIA Corporation, Inkscape, Microsoft OneDrive, Krita, Perplexity, Unity Hub, obs-studio, Grok Bot, Git | 0.4-0.9 GB each (~7.6 GB together) | various | Everyday tools | KEEP | All installed and in use (Grok Bot 1.0.3, OBS 32.1.2, Krita 5.2.13, Unity Hub 3.18.2, etc.). |
| 25 | C:\Users\lilli\Downloads\Stage2-DetailingPlaylist.zip | 0.9 GB | 11/17/2025 | Class video playlist (3D modelling course) | KEEP (personal) | Personal coursework. his partner's Full Sail class files (Baker_his partner_3DF_..., FinalSetUp) sit next to it. |
| 26 | C:\ProgramData\NVIDIA Corporation | 0.8 GB | 11/30/2026 | NVIDIA graphics driver data | KEEP | Live system data. |
| 27 | C:\Program Files (x86)\Google\GoogleUpdater | 0.8 GB | 11/30/2026 | Google's updater and the Chrome installer copies it keeps | KEEP | It manages its own files. |
| 28 | C:\Users\lilli\Downloads\kimi_3.0.26.exe | 0.7 GB | 7/4/2026 | Old installer for the Kimi app | CLEAN | Kimi is installed at a newer version (3.2.27, per Windows' installed-apps list). The installer can be downloaded again any time. |
| 29 | C:\Users\lilli\Downloads\kimi_3.0.26--downloadid-0ca9ad...e5.exe | 0.7 GB | 7/4/2026 | A second copy of the same old Kimi installer | CLEAN | Same byte size as #28 (777,186,296), downloaded 3 minutes later. Kimi is already installed at a newer version. |
| 30 | C:\Users\lilli\Downloads\Stage1-ProjectSetUpandBlockingOutPlaylist.zip | 0.6 GB | 11/16/2025 | Class video playlist (3D modelling course) | KEEP (personal) | Personal coursework. |
| 31 | C:\Program Files (x86)\BlueStacks X_msi5 | 0.5 GB | 6/28/2024 | BlueStacks, an Android game player that came preinstalled from MSI | NOT SURE (small) | It is not in Windows' installed-apps list and has not changed since 2024. **Settle it:** look in Settings > Apps for "BlueStacks". If it is listed, uninstall it there. If not, the folder is an orphan, safe to remove but tiny. |
| 32 | C:\Users\lilli\Downloads\syl (1.0)\syl\node_modules | 0.4 GB (25,919 files) | 5/1/2026 | Downloaded helper code for a small web app called "syl" | CLEAN | Rebuilds itself. The project's `package.json` and `package-lock.json` stay, and running `npm install` puts the same code back. **The rest of the `syl` folder (its code and its `data.db` data file) is KEEP.** |
| 33 | C:\Users\lilli\Downloads\EpicInstaller-18.10.0.msi | 0.3 GB | 10/27/2025 | Installer for the Epic Games Launcher | CLEAN | The launcher is installed (Windows lists Epic Games Launcher 1.3.155). The installer can be downloaded again. |
| 34 | C:\Users\lilli\OneDrive | lists 10.1 GB; **only 0.37 GB actually on this disk** | 11/28/2026 | Jaron/his partner's OneDrive (Desktop, Documents, Pictures point here) | KEEP (personal) | 9.7 GB of it is cloud-only placeholders that take no disk space. Deleting anything here deletes it from the cloud too. Nothing to gain. |
| 35 | C:\Users\lilli\iCloudDrive | lists 1.9 GB; 0.01 GB on disk | - | iCloud Drive | KEEP (personal) | Cloud-only placeholders. Nothing to gain. |

## Groups under 300 MB each (worth listing because they add up)

| Path | Size | Category | Evidence |
|---|---|---|---|
| Downloads: 26 more installers (Cursor x2, VS Code x3, OBS x2, Grok Bot 0.47 / 0.78.1 x2 / 0.79.2 / 1.2.3, Notion, Krita, Google Drive setup, Maya web installer, node, cloudflared, Comet, Chrome, Claude, Codex x2, Photoshop setup, Xencelabs, python-manager) | ~2.4 GB | CLEAN (25 of them) | Each app is installed at the same or a newer version (Cursor 3.16.17 vs 3.12.30 installers; VS Code 1.137 vs 1.122.1; OBS 32.1.2). All can be downloaded again. **One exception, NOT SURE:** `Grok_Bot_1.2.3_Setup.exe` (11/22) is newer than the installed Grok Bot 1.0.3. Keep it until someone checks whether 1.2.3 is meant to be installed. |
| Downloads: 16 texture zips (*_4K-PNG.zip) + texture folders + class folders (Week1_Shapes_and_Form, Sword, Scissors, MrPotatoHead, Me Model, Optimus, Door, macguffin prop ...) | ~2.8 GB zips + small folders | KEEP (personal) | 3D class work and the textures that go with it. A few textures are there both as a zip and as an unzipped folder (e.g. Leather033A); those copies are small. |
| C:\ProgramData\Epic\EpicGamesLauncher\EpicOnlineServicesInstaller.exe | 0.28 GB | NOT SURE (tiny) | Epic keeps it for repairs. Leave it. |
| C:\Users\lilli\Desktop, Pictures, Music | ~0 GB | KEEP | Empty or almost empty on this disk (Desktop and Pictures really live in OneDrive). |
| C:\$Recycle.Bin | 0 GB | - | Already empty. |

## Notes

**Which projects use Unreal 5.6 vs 5.8 (searched every .uproject under C:\Users\lilli, skipping AppData/OneDrive/iCloud):**
- 5.6: only `C:\Users\lilli\TesseraUE\TesseraUE.uproject` (7/25/2026, 70 MB test). The Tessera world kit's Unreal adapter was checked against 5.6.1.
- 5.8: the news project `C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject` (11/29), plus Documents\Unreal Projects (CurtisAILab, Greyline,
  GrokMCPTest_8F2K317, ModKitDemo), Documents\ModKitAuditV12, Projects\syl-survey\versions (Kurearthis, SpaceYouLand), and the three
  accumulation-sort clones (Kurearthis, New-Age-Of-War, SpaceYouLand).
- No scheduled task or script in AI-Shared mentions UE_5.6.

**Which projects use which Unity:** 6000.4.9f1 is used only by UnityProjects\HeartbeatSimWorldUnity (6/6). 6000.4.11f1 is used by the Tessera
Unity verify-project (and its accumulation-sort copy). No AI-Shared tool points at either Unity program.

**The news is safe from everything in this file.** The news render needs Unreal 5.8, the NecklaceFilm project, the Visual Studio build tools and the
Epic Launcher. All four are KEEP. Nothing marked CLEAN or NOT SURE is used by the news, the nightly Integrity Test or any scheduled task found.

**How much this area could free:**
- CLEAN now: ~4.4 GB (old installers 4.05 GB + syl node_modules 0.37 GB). Small, but zero risk.
- NOT SURE, after one check each: ~54 GB (Unreal 5.6 25.8, old Unity 11.6, Docker 11.1, Photoshop 2025 4.7, Epic update files 1.1, BlueStacks 0.5).
  Each comes off through its own uninstaller (Epic Launcher, Unity Hub, Windows Settings > Apps, Creative Cloud), never by deleting the folder.
  That way the app's records stay correct, and each one can be reinstalled for free if it is ever needed.

**Outside this area, seen in passing (for whoever maps AppData):**
- `C:\Users\lilli\AppData\Local\Google\DriveFS` = 6.6 GB. These are Google Drive for desktop's local copies (account folder 5.75 GB, Logs 0.49 GB,
  lost_and_found 0.35 GB). KEEP. lost_and_found can hold files that never finished uploading. To shrink it, change the Drive app's own settings
  (stream instead of mirror); never delete it by hand.
- The G: drive is that Google Drive (a cloud drive), not a second physical disk. Its "free space" mirrors C:.
- Docker's data disk (7.2 GB, see #5) also lives in AppData.

**For the daily plan Jaron asked for ("plan as we go"):** in this area the daily growth is Downloads (new installers every week or two: Grok Bot
had 6 setups in 3 months). A safe daily rule: an installer in Downloads whose app is already installed at the same or a newer version = CLEAN.
Keep the newest installer of each app if its version is newer than what is installed. Everything else in Downloads, Documents, Videos,
OneDrive and iCloud is personal and never auto-cleaned.
