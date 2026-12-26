# draws the made up silver dollar larger than the game needs it, with the game's own drawing code (read only)
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'C:/Users/lilli/AI-Shared/agents/dello/defender/canal/build'); import exhibits as E; from art import *; import numpy as np
T=sys.argv[1]
for f,n in(('eagle','a'),('one','b')): H,c=E.coin_relief(f,1024); pic(c).save(T+'/coin_%s.png'%n); nmap(H*.00042,.0381/1024,1.5).save(T+'/coin_%s_n.png'%n); print(f,H.min(),H.max())
def hand_card(name,items):
    N=1536; im=E.paper(N,N,(243,241,234),5,4)
    for p,s,h,c,w in items: hand(im,(int(p[0]*N),int(p[1]*N)),s,int(h*N),c,w=w,seed=3)
    im.save(T+'/card_%s.png'%name)
hand_card('front',[((.34,.155),'1889',.098,(70,70,74),.075)]); hand_card('back',[((.092,.157),'E.N. thank you',.113,(34,46,120),.085),((.34,.957),'10/17',.107,(34,46,120),.085)]); print('ok')
