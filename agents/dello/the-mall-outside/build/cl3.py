import json; exec(open('closelist.py').read().split("H=len(L)")[0]); L=[]
add('esc-foot',0,S,1,(-7.6,11.2),(-6.0,12.4),.5); add('esc-foot2',0,S,1,(-7.9,12.9),(-5.6,12.9),.4); add('esc-top-side',1,S,1,(7.6,15.8),(5.9,14.2),.5)
for i,(x,y) in enumerate(((-2.9,2.4),(-2.9,5.0),(-2.9,7.6),(0,6.4),(2.9,2.4),(2.9,5.0),(2.9,7.6))): X=8+x; Y=22+y; sx=-1 if x>0 else 1 if x<0 else 0; add('cast%d'%i,0,S,2,(X+sx*.85,Y-(0 if sx else .85)),(X,Y),1.66,1.6)
for i,x in enumerate((-2.4,-.8,.8,2.4)): add('castb%d'%i,0,S,2,(8+x,22+10.5-.95),(8+x,32.5),1.66,1.6)
json.dump(L,open('cl3.json','w'))
