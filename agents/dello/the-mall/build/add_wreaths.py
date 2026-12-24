# six real wreaths on the glass beside the three doors (after mend_out.py took the flat ones away). Safe to run again.
import json,math,os
H=os.path.dirname(os.path.abspath(__file__)); f=H+'/../site/mall/assets/core/mall.json'; d=json.load(open(f,encoding='utf8')); d['slots']=[s for s in d['slots'] if s.get('tag')!='doorwreath']
A={'out_lot':-54,'out_main':90,'out_trail':234}
for o,x,y,z,n,_ in json.load(open(H+'/wreaths.json')): d['slots'].append({'s':'hall','x':round(x,3),'y':round(y,3),'z':round(z-.375,3),'h':(A[o]-90)%360,'w':.8,'d':.2,'t':.8,'tag':'doorwreath','on':'hang'})
json.dump(d,open(f,'w',encoding='utf8',newline='\n'),separators=(',',':'),ensure_ascii=False); print(len(d['slots']),'slots')
p=H+'/pins.json'; P=json.load(open(p,encoding='utf8')); P['slots']['hall/doorwreath']=['winter-wreath']; P.setdefault('repeat',{})['hall/doorwreath']=True; P['scale']['throw-pillows']=.74; json.dump(P,open(p,'w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=0)
