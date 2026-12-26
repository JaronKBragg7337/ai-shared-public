# Unreal off from Sunday Dec 27 (Jaron, 12/23 11:35 AM). Run once, AFTER Saturday's show is up:  python apply.py [--go]
# Without --go it only writes run_rendered_news.new.ps1 beside this file and shows what would change.
# After it: the drawn show is the whole night. If it doesn't make it, it gets one more try; only then does Unreal run, as the last way to
# have a show before noon. Back to rendering Unreal every night: make an empty file projects/news-show/UNREAL-ON.
import difflib,os,shutil,subprocess,sys
H=os.path.dirname(os.path.abspath(__file__)); P='C:/Users/lilli/AI-Shared/projects/news-show/pipeline/run_rendered_news.ps1'
raw=open(P,'rb').read(); bom=raw.startswith(b'\xef\xbb\xbf'); s=raw.decode('utf-8-sig'); nl='\r\n' if '\r\n' in s else '\n'
if '$UnrealOff' in s: sys.exit('already in')
a='  Publish-Drawn'+nl+'  if ($DrawnOnly) {'; assert s.count(a)==1
b=nl.join(['  Publish-Drawn',
 '  # UNREAL OFF from Sunday Dec 27, 2026 (Jaron 12/23). The drawn show is the whole night: a second try if the first one fails, and Unreal',
 '  # only if both did. Every night with Unreal again: make an empty file projects\\news-show\\UNREAL-ON.',
 '  $UnrealOff = ($Date -ge "2026-12-27") -and -not $RenderOnly -and -not (Test-Path $DrawnOff) -and -not (Test-Path "C:\\Users\\lilli\\AI-Shared\\projects\\news-show\\UNREAL-ON")',
 '  if ($UnrealOff -and -not $DrawnLive) { Say "drawn show did not make it - one more try before Unreal"; Rest 60; Publish-Drawn }',
 '  # the off-PC backup and the daily clean-up know a finished show by this name, so the drawn film stands there too',
 '  if ($UnrealOff -and $DrawnLive) { try { Copy-Item $DrawnFilm ("C:\\Users\\lilli\\Projects\\necklace-unreal\\Saved\\MovieRenders\\Ep_" + ($Date -replace "-", "") + ".mp4") -Force } catch { Say "backup copy of the film failed (show is live): $_" } }',
 '  if ($DrawnOnly -or ($UnrealOff -and $DrawnLive)) {'])
n=s.replace(a,b,1); N=H+'/run_rendered_news.new.ps1'; open(N,'wb').write((b'\xef\xbb\xbf' if bom else b'')+n.encode('utf-8'))
print(''.join(difflib.unified_diff(s.splitlines(1),n.splitlines(1),'now','new',n=1)))
c=subprocess.run(['powershell','-NoProfile','-Command',"$e=$null;[void][System.Management.Automation.Language.Parser]::ParseFile('%s',[ref]$null,[ref]$e);$e.Count"%N.replace('/','\\')],capture_output=True,text=True).stdout.strip(); print('syntax errors:',c)
if '--go' in sys.argv:
    assert c=='0'; shutil.copy2(P,H+'/run_rendered_news.before.ps1'); shutil.copy2(N,P); print('IN. The old one is beside this file: run_rendered_news.before.ps1')
