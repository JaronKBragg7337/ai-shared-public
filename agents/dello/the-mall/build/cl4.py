import json; exec(open('closelist.py').read().split("H=len(L)")[0]); L=[]
add('fountain',0,S,0,(0,6.6),(0,2.0),.9); add('fountain-close',0,S,1,(0.4,4.0),(0,2.0),.5); add('fountain-top',0,S,1,(0.5,4.4),(0,0),1.6); add('fountain-up',1,S,3,(1,15.6),(0,2),-4.6); add('plinth',0,S,3,(-10.4,23.2),(-10.4,24.9),.8); add('person',0,S,2,(9.0,25.6),(10.9,27),.3); add('bike',0,S,4,(0,23.4),(0,25.5),.3)
json.dump(L,open('cl4.json','w'))
