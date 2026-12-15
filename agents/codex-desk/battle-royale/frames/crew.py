def crew(base,angle,coat=blaze,number='07',leader=True):
 global parent
 root=obj(None,'Operator '+number,None,base,(0,0,angle));parent=root
 # Adult figure 1.86 m in layered rain gear, face obscured by a sun visor.
 for side in [-1,1]:
  foot=(side*.171,.16*side,.12)
  knee=(side*.162,side*.09-.068,.546)
  hip=(side*.114,.018,.938)
  limb(foot,knee,.087,ink,.81,1.02);limb(knee,hip,.111,ink,.9,1.04)
  x,y,z=foot
  box((x,y-.056,.043),(.146,.312,.074),night,.028)
  oval((x,y-.084,.096),(.076,.155,.065),dark)
  oval((x,y,.15),(.075,.096,.115),night)
  for h in range(5):pipe((x-.053,y-.102+h*.009,.13+h*.013),(x+.053,y-.112+h*.009,.143+h*.013),.004,strap)
  x,y,z=knee
  box((x,y-.075,z),(.159,.09,.182),dark,.035,(.13*side,0,0))
  box((x,y-.122,z),(.131,.028,.127),strap,.022)
  for t in [.413,.604,.776]:
   xx=side*(.165-(t-.5)*.13);yy=side*(1-t)*.175-.048
   shell([(xx,yy,t,.101,.11),(xx,yy,t+.026,.105,.118)],night,24,0,0)
  box((side*.227,side*.055,.761),(.074,.143,.171),strap,.023)
  box((side*.267,side*.055,.8),(.018,.151,.055),ink,.01)
 shell([(0,0,.86,.155,.11),(0,0,.939,.214,.147),(0,0,1.018,.188,.122),(0,-.01,1.09,.181,.132),(0,-.03,1.19,.199,.132),(0,-.05,1.337,.241,.151),(0,-.055,1.432,.256,.133),(0,-.066,1.49,.196,.122),(0,-.068,1.51,.116,.091)],ink,44,.044)
 shell([(0,0,1.02,.204,.144),(0,-.005,1.084,.211,.148)],night,36,0,0)
 box((0,-.145,1.05),(.104,.033,.063),steel,.008)
 # High flotation collar and layered front panel.
 shell([(0,-.014,1.128,.185,.148),(0,-.03,1.31,.224,.17),(0,-.05,1.433,.214,.148),(0,-.055,1.474,.143,.097)],strap,32,.014)
 box((0,-.205,1.334),(.262,.07,.19),ink,.025,(-.055,0,0))
 for j in range(5):
  box((0,-.246,1.27+j*.031),(.212,.012,.017),night,.004)
 for side in [-1,1]:
  for j in range(3):
   x=side*(.052+j*.066);y=-.194+.028*j
   box((x,y,1.188),(.063,.075,.135),strap if j!=1 else dark,.011,(0,0,side*j*.21))
   box((x,y-.04,1.21),(.061,.016,.055),ink,.005,(0,0,side*j*.21))
   box((x,y-.052,1.204),(.018,.008,.024),night,.002)
  # Shoulder harness; cord, buckle, seam and embroidered marks.
  x=side*.151
  for shift in [-.019,-.004,.011,.024]:
   pathline([(x+shift,.097,1.22),(x+shift,.048,1.465),(x+shift,-.052,1.507),(x+shift,-.142,1.469),(x+shift,-.211,1.378),(x+shift,-.192,1.207)],.012,night if shift==-.019 else strap)
  box((x,-.223,1.39),(.075,.022,.053),dark,.008)
  box((x,-.237,1.391),(.059,.005,.011),ceram,.001)
  box((side*.196,-.049,1.04),(.1,.102,.107),ink,.012)
  sx=side*.242;ex=side*.315;ey=.061 if side>0 else -.154
  wx=side*.302;wy=-.137 if side>0 else -.325
  wt=.865 if side>0 else .96
  limb((ex,ey,1.145),(sx,-.048,1.454),.086,ink,.81,1.13)
  limb((wx,wy,wt),(ex,ey,1.157),.072,ink,.78,1.02)
  # Shaped rain cover on shoulder; padded elbow, cuffs and articulated glove.
  shell([(side*.283,-.04,1.30,.081,.091),(side*.283,-.04,1.319,.09,.105),(side*.256,-.051,1.437,.104,.116),(side*.245,-.068,1.502,.096,.093),(side*.214,-.067,1.507,.042,.052)],coat,36,.008,2)
  oval((ex,ey+.044,1.145),(.076,.039,.071),dark)
  for t,m in [(.015,night),(.043,strap),(.068,dark)]:
   pos=wy+(ey-wy)*t/(1.157-wt)
   shell([(wx,pos,wt+t,.072,.076),(wx,pos+.011,wt+t+.023,.075,.081)],m,24,0,0)
  box((wx+side*.068,wy+.045,wt+.037),(.037,.093,.082),dark,.012)
  box((wx+side*.089,wy+.045,wt+.038),(.009,.06,.046),teal,.004)
  oval((wx,wy-.03,wt-.033),(.041,.063,.075),night,(-.3,0,0))
  for f in range(4):
   y=wy-.075+f*.023;z=wt-.074+abs(f-1)*.006
   knuckle=(wx,y,z);middle=(wx-side*.009,y-.012,z-.042);tip=(wx-side*.033,y-.007,z-.058)
   pathline([knuckle,middle,tip],.011,night)
   oval(knuckle,(.017,.016,.019),steel,n=12);oval(tip,(.011,.011,.012),night,n=12)
  oval((wx-side*.037,wy-.059,wt-.038),(.018,.026,.047),night,(-.31,.28*side,0),14)
  # Raised sleeve seams and stretch marks on the overalls.
  pathline([(side*.331,-.088,1.306),(side*.356,ey-.041,1.22),(side*.365,ey-.04,1.13),(side*.349,wy-.008,wt+.098)],.005,strap)
  # Arm insignia.
  box((side*.348,-.066,1.414),(.035,.085,.086),ink,.013,(0,-side*.24,0))
  for i in range(3):box((side*.366,-.071+i*.019,1.414),(.006,.009,.041),ceram,.001,(0,-side*.24,0))
 pathline([(-.124,-.267,1.356),(-.119,-.267,1.356),(-.116,-.267,1.364),(-.11,-.267,1.346),(-.107,-.267,1.356),(-.098,-.267,1.356)],.002,dark)
 for j in range(3):
  box((-.035+j*.014,-.25,1.394),(.007,.013,.036),coat,.001,(0,.33,0))
 # Pack with straps, recessed lighting, hinge studs and a docking rotor.
 box((0,.161,1.293),(.341,.19,.451),night,.048)
 box((0,.245,1.313),(.297,.081,.375),strap,.022)
 for s in [-1,1]:
  box((s*.149,.238,1.32),(.057,.11,.384),coat,.018)
  for j in range(3):box((s*.149,.297,1.183+j*.129),(.056,.012,.033),steel,.006)
  pathline([(s*.14,.238,1.4),(s*.214,.188,1.399),(s*.211,.12,1.236),(s*.138,.185,1.13)],.01,dark)
 for j in range(5):box((0,.292,1.138+j*.021),(.192,.019,.012),dark,.003)
 for mat0,rr,r0 in [(steel,.103,.024),(dark,.075,.021),(teal,.064,.005)]:
  ring((0,.317,1.353),rr,r0,mat0)
 text3(number,(0,.326,1.357),.066,white,(pi/2,0,pi))
 box((-.115,-.249,1.341),(.071,.026,.099),steel,.009)
 box((-.115,-.265,1.357),(.054,.006,.04),teal,.004)
 box((.042,-.254,1.348),(.126,.016,.044),dark,.004)
 text3('T  /  '+number,(.042,-.264,1.349),.029,white)
 for i in range(3):box((.016+i*.023,-.254,1.291),(.014,.012,.008),teal,.002)
 shell([(0,-.05,1.454,.153,.147),(0,-.057,1.504,.178,.15),(0,-.078,1.556,.145,.136),(0,-.084,1.576,.117,.13)],night,38,.03)
 for k in range(3):
  ring((0,-.067,1.505+k*.018),.147-k*.004,.011,ink,2)
 head=obj(None,'Head',None,(0,-.084,1.672),(.005,0,-.035 if leader else .26));head.scale=(.9,.93,.96);parent=head
 # Curved dark faceplate framed in ceramic. Human scale, no exposed identity.
 shell([(0,-.042,-.132,.086,.102),(0,-.012,-.103,.123,.132),(0,.004,-.036,.14,.167),(0,.004,.052,.143,.17),(0,.018,.112,.109,.147),(0,.012,.157,.059,.089),(0,0,.166,.014,.029)],dark,44,0,2)
 shell([(0,.012,.027,.158,.185),(0,.012,.08,.152,.18),(0,.019,.132,.124,.146),(0,.022,.165,.078,.102),(0,.026,.18,.029,.032)],ceram,48,0,2)
 oval((0,-.105,.003),(.137,.116,.095),copper,(.03,0,0),42)
 for h,m in [(.059,night),(.067,coat),(-.064,dark)]:
  pts=[]
  for i in range(29):
   a0=(i/28-.5)*2.55;pts.append((.147*sin(a0),-.078-.131*cos(a0),h+.02*abs(sin(a0))))
  pathline(pts,.009,m)
 box((0,-.171,-.085),(.162,.07,.078),night,.026,(.27,0,0))
 for j in range(6):box(((j-2.5)*.019,-.212,-.089),(.007,.008,.031),steel,.002,(.27,0,0))
 for d in [-1,1]:
  box((d*.144,-.018,-.008),(.042,.118,.151),ink,.016)
  ring((d*.168,-.024,-.008),.044,.012,steel,0)
  box((d*.171,-.024,-.008),(.012,.052,.014),teal,.003)
  box((d*.131,.062,.092),(.022,.093,.031),coat,.007)
  pathline([(d*.142,.01,-.063),(d*.178,.07,-.108),(d*.163,.132,-.157),(d*.114,.241,-.233)],.013,night)
 box((0,-.157,.093),(.101,.07,.05),dark,.012,(.17,0,0))
 box((0,-.194,.095),(.077,.006,.011),lit,.003)
 parent=None
 root.scale=(.924,.975,1.02)
 return root
