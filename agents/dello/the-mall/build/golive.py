# the next mall becomes the mall: python build/golive.py [--go]   Without --go it only says what would change. Copies site/ and build/ into the-mall, and lists what has to leave the live site.
import filecmp,os,shutil,sys
H=os.path.dirname(os.path.abspath(__file__)); N=os.path.normpath(H+'/..'); L=os.path.normpath(N+'/../the-mall'); GO='--go' in sys.argv
def files(r,skip=()):
    o={}
    for d,ds,fs in os.walk(r):
        ds[:]=[x for x in ds if x not in skip]
        for f in fs: p=os.path.join(d,f); o[os.path.relpath(p,r).replace('\\','/')]=p
    return o
a,b=files(N+'/site/mall'),files(L+'/site/mall'); new=[p for p in a if p not in b]; ch=[p for p in a if p in b and not filecmp.cmp(a[p],b[p],False)]; gone=[p for p in b if p not in a]
print('new',len(new),'changed',len(ch),'to take away',len(gone),gone[:12],'|',round(sum(os.path.getsize(a[p]) for p in new+ch)/1e6),'MB')
bad=[p for p in gone if not p.startswith('get/')]; print('take away outside the downloads (look first):',bad[:10])
if GO:
    if bad: sys.exit('stopped: files outside get/ would go')
    for p in new+ch: t=L+'/site/mall/'+p; os.makedirs(os.path.dirname(t),exist_ok=True); shutil.copy2(a[p],t)
    # HOLD since 12/23 10:29 AM (Jaron, through Claude): nothing is removed until he says. What would have left is only written down.
    lp=L+'/build/would-leave.txt'; old=open(lp).read().split() if os.path.exists(lp) else []      # what was still waiting to leave stays on the list
    open(lp,'w',newline='\n').write('\n'.join(sorted({g for g in [*old,*('mall/'+p for p in gone)] if g[5:] not in a}))+'\n')
    for p,f in files(N+'/build',('shots_tmp','__pycache__','kept')).items(): t=L+'/build/'+p; os.makedirs(os.path.dirname(t),exist_ok=True); shutil.copy2(f,t)
    print('copied; nothing removed; what would leave is in build/would-leave.txt')
