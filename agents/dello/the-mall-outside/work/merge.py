# the newest main scripts with only my parts put in, for testing
import os,shutil,re
M='../the-mall/site/mall/js/'; O='work/merged/'; shutil.rmtree(O,True); os.makedirs(O); os.makedirs('work/old',exist_ok=True)
for f in os.listdir(M):
    if f.endswith('.js'): shutil.copy(M+f,O+f); shutil.copy(M+f,'work/old/'+f)
rd=lambda p:open(p,encoding='utf8',newline='').read()
mine=rd('site/mall/js/stage.js'); s=rd(O+'stage.js'); k=' // trees past the snow'; k2=' // everything past the doors'; assert k in s
nl='\r\n' if '\r\n' in s else '\n'; s=s[:s.index(k)]+mine[mine.index(k2):].replace('\r\n','\n').replace('\n',nl); open(O+'stage.js','w',encoding='utf8',newline='').write(s)
for f in('escalator.js','outside.js','yard.js'): shutil.copy('site/mall/js/'+f,O+f)
m=rd(O+'main.js'); m=m.replace('clamp(nx,-60,60)','clamp(nx,-100,100)').replace('clamp(ny,-60,60)','clamp(ny,-100,100)'); open(O+'main.js','w',encoding='utf8',newline='').write(m)
print('merged',len(os.listdir(O)))
