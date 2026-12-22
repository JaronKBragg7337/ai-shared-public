from build import *
from difflib import unified_diff
page=render()
path='powermap/indiana/income-tax/index.html'
site=(D/'live-v1/index.html').read_text(encoding='utf8')
def fix(t):
 return (t.replace('href="brief-','href="/indiana/income-tax/brief-')
          .replace('href="edition-','href="/indiana/income-tax/edition-')
          .replace("fetch('./',","fetch(location.pathname,")
          .replace("a.href='./#'+cards","a.href=location.pathname+'#'+cards"))
patch=''.join(unified_diff(page.splitlines(True),fix(page).splitlines(True),'a/'+path,'b/'+path,n=3))
assert fix(page).count('/indiana/income-tax/brief-')==6
(D/'slash-fix.patch').write_text(patch,encoding='utf8',newline='\n')
(D/'slash-preview.html').write_text(fix(site),encoding='utf8',newline='\n')
print('Patch size',len(patch))
tmp=D/'patch-test'
(tmp/path).parent.mkdir(exist_ok=True,parents=True)
(tmp/path).write_text(page,encoding='utf8',newline='\n')
subprocess.run(['git','apply',str(D/'slash-fix.patch')],cwd=tmp,check=True)
assert (tmp/path).read_text(encoding='utf8')==fix(page)
print('Patch applies to original without stamping')
