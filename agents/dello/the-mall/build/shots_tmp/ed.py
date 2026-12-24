import sys
def ed(f,L):
    f='site/mall/js/'+f if not f.startswith(('build','site')) else f
    t=open(f,encoding='utf8').read()
    for a,b in L:
        assert t.count(a)==1,(f,t.count(a),a[:110])
        t=t.replace(a,b)
    open(f,'w',encoding='utf8',newline='\n').write(t)
