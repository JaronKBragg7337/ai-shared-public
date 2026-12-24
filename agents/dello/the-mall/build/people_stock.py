# writes stock/people.json, the Casting shop's list
import json,os; H=os.path.dirname(os.path.abspath(__file__))
W={ # name: (title, what, Road page)
'feller':('Tree feller','He cuts the tree on The Road. Orange hard hat with ear muffs, a green work jacket and brown leg guards.','/road/harvest/'),
'operator':('Machine operator','She runs the machines on The Road. White hard hat and a bright safety vest.','/road/harvest/'),
'trucker':('Truck driver','He hauls the logs on The Road. Dark blue cap, striped shirt and jeans.','/road/highway/'),
'sawyer':('Sawyer','He runs the saw at the mill on The Road. Yellow hard hat, ear muffs and an orange safety vest.','/road/sawmill/'),
'grader':('Lumber grader','He looks over the boards on The Road. Blue hard hat, safety glasses and work overalls.','/road/drying/'),
'joiner':('Joiner','She joins the wood in the workshop on The Road. Long brown apron and safety glasses.','/road/workshop/'),
'maker':('Furniture maker','He builds and sprays the furniture on The Road. Brown cap, ear muffs, safety glasses and work overalls.','/road/workshop/'),
'seller':('Store seller','She sells the finished furniture in the store on The Road. Striped blouse, dark skirt and a neat bob.','/road/store/'),
'clerk':('Desk clerk','He works the order desk in the store on The Road. Plain blue tee and jeans.','/road/store/'),
'shopper':('Shopper','She is out looking for furniture on The Road. Plain blue tee, jeans, hair tied back.','/road/store/'),
'guest':('Young shopper','He wanders the store on The Road with a coffee. Plain blue long-sleeve top and jeans.','/road/store/'),
'elder':('Older shopper','Silver hair, plain blue tee, denim shorts and boots. She walks the store on The Road.','/road/store/'),
'buyer':('Buyer','He takes the finished piece home at the end of The Road. Green jacket and jeans.','/road/store/')}
L=[dict(id='person-'+n,name=t,shop='people',what=w+' Comes with bones, a walk and a standing move.',maker='MakeHuman community base, dressed and rigged by Heartbeat Observatory',license='CC0',license_url='https://creativecommons.org/publicdomain/zero/1.0/',source='http://www.makehumancommunity.org/',**{'from':'The Road'},from_url=u,share=True,big=False,kind='person') for n,(t,w,u) in W.items()]
json.dump(L,open(H+'/../stock/people.json','w',encoding='utf8'),indent=1); print(len(L),'people listed')
