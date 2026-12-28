# Paints the flyer: the shared paint.py, plus the flyer's own marks (crest, beak, neck rings, wing tips, dapples). paint.py itself is not changed.
#   python flyer_paint.py flyer 4096 1,2,3
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'paint.py')).read()
MARKS='''
def marks(C,nm,tag,X,Y,Z,N,n1,n2,n3,st,d):
    """extra colours by place on the body (rest pose: wings open, head joint at y -3.01, z 3.58)"""
    k=st['marks']; c_=lambda q: lin(*k[q])[:,None,None]; w=(n2-.5); f=-(Y+3.013); h=Z-3.581; nz=N[2]
    def put(C,q,m,a=1.): m=(m*a*k.get('full',1.)).clamp(0,1); return C*(1-m)+c_(q)*(.86+.28*n1)*m
    band=lambda v,c,hw,s=.008: sm(hw+s,hw-s,(v-c+.05*w).abs()); over=lambda v,c,s=.012: sm(c-s,c+s,v+.06*w); is_=lambda *q: any(t in nm for t in q)
    body=tag!='belly' and 'crest' not in nm
    if body and k.get('dapple',1): 
        q=n2*.62+n1*.38; C=put(C,'dark',sm(.535,.560,q)*sm(-.35,.45,nz)*(1-.0*q),.85); C=put(C,'light',sm(.455,.435,q)*sm(.0,.7,nz)*sm(.52,.60,n3*.4+n1*.6),.8)
    if is_('thigh','shin','knee','ankle','toe'): v=Z*4.6+.5*Y+.35*w; fr=(v-torch.floor(v)-.5).abs(); C=put(C,'dark',sm(.12,.10,fr)*sm(-.1,.3,N[0].abs()),.9)
    if is_('neck_'):
        t=-Y*.75+Z*.66
        for c,hw,q in((4.40,.055,'coral'),(4.22,.022,'yellow'),(4.06,.045,'coral'),(3.86,.018,'yellow'),(3.72,.030,'coral')): C=put(C,q,band(t,c,hw))
    if is_('crest'):
        u=-f*.94+h*.34; C=put(C,'coral',torch.ones_like(d)); C=put(C,'deep',sm(.75,-.55,u+.10*w),.55)
        for c,hw in((.20,.070),(.56,.060),(.88,.048),(1.15,.034)): C=put(C,'yellow',band(u,c+.35*(h-.5),hw))
        C=put(C,'dark',over(u,1.42)); C=put(C,'dark',sm(.040,.030,d)*0.)
    if is_('crown','cheek'): C=put(C,'dark',sm(.075,.055,(h-.095+.10*(f-.42).clamp(max=0)+.03*w).abs())*sm(.66,.58,f)); C=put(C,'yellow',sm(.016,.010,(h-.185+.10*(f-.42).clamp(max=0)+.03*w).abs())*sm(.60,.5,f))
    if is_('beak_','lip','jaw_'):
        C=put(C,'coral',over(f,1.60)*(1-over(f,2.16))); C=put(C,'yellow',band(f,1.56,.034)); C=put(C,'yellow',band(f,1.40,.014)); C=put(C,'dark',over(f,2.16))
        if is_('lip'): C=put(C,'coral',sm(-.085,-.095,h+.02*w)*over(f,.36))
    if is_('armtop','mctop','fing_'):
        C=put(C,'coral',over(X,4.74)); C=put(C,'yellow',band(X,4.66,.028)); C=put(C,'yellow',band(X,3.46,.022)); C=put(C,'coral',band(X,3.38,.040)); C=put(C,'yellow',band(X,1.98,.020)); C=put(C,'coral',band(X,1.90,.040))
    if is_('slat_'): C=put(C,'yellow',band(Y,.40,.016)); C=put(C,'coral',over(Y,.46))
    if is_('jet_a','jet_b'): C=put(C,'yellow',sm(.510,.500,Y))
    if is_('jet_c'): C=put(C,'coral',over(Y,.98))
    if is_('vane'): C=put(C,'coral',over(X,.33)); C=put(C,'yellow',band(X,.30,.012))
    if is_('tail_'): C=put(C,'coral',over(Y,1.70)); C=put(C,'yellow',band(Y,1.66,.014))
    if is_('knuckle'): C=put(C,'coral',torch.ones_like(d))
    return C
'''
def swap(a,b):
    global src
    assert src.count(a)==1,'paint.py changed: '+a[:50]; src=src.replace(a,b)
swap("for idx,I in enumerate(ISL):",MARKS+"for idx,I in enumerate(ISL):")
swap("        C=C*(1+tint+.16*(n1-.5)+.05*(n3-.5))","        if st.get('marks'): C=marks(C,nm,tag,X,Y,Z,N,n1,n2,n3,st,d)\n        C=C*(1+tint+.16*(n1-.5)+.05*(n3-.5))")
exec(compile(src,'paint.py + flyer marks','exec'))
