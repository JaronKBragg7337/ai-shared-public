def kite(p,ang=0,s=1,skin=ceram):
 global parent
 hub=obj(None,'Railbird',None,p,(.1,-.13,ang));hub.scale=(s,s,s);parent=hub
 # Folded delivery drone, open ring rotors and a central optical eye
 oval((0,0,.005),(.143,.153,.095),steel)
 shell([(0,0,.009,.165,.161),(0,.006,.049,.147,.146),(0,.019,.103,.093,.109),(0,.02,.114,.036,.049)],skin,40)
 box((0,-.106,-.019),(.197,.119,.095),dark,.027)
 oval((0,-.156,-.015),(.051,.044,.051),glass)
 ring((0,-.18,-.015),.045,.007,teal)
 oval((0,-.198,-.015),(.017,.01,.017),lit)
 for i in [-1,1]:
  for j in [-1,1]:
   x,y=i*.196,j*.136
   pipe((0,0,.027),(x,y,.042),.026,ink)
   ring((x,y,.051),.115,.015,dark,2)
   ring((x,y,.07),.111,.008,skin,2)
   for t in range(3):
    a=t*2*pi/3;pipe((x,y,.062),(x+.109*cos(a),y+.109*sin(a),.062),.004,steel)
   oval((x,y,.06),(.022,.022,.025),dark)
   oval((x+i*.117,y,.054),(.016,.018,.012),red if i<0 else teal)
  pathline([(i*.07,-.03,-.057),(i*.13,-.05,-.109),(i*.122,.08,-.109)],.007,steel)
 text3('09',(0,-.145,.051),.04,dark)
 parent=None
def railing(x,y,z,length,axis=0):
 def pos(t,h):return (x+length*t*(not axis),y+length*t*axis,z+h)
 for j in range(int(length/1.8)+2):
  t=j/(int(length/1.8)+1)
  pipe(pos(t,0),pos(t,1.055),.042,steel)
  box(pos(t,.083),(.143,.143,.16),dark,.015)
 for h in [.38,.72,1.05]:pipe(pos(0,h),pos(1,h),.046,honey if h==1.05 else steel)
def lightpole(x,y,z,h=3):
 pipe((x,y,z),(x,y,z+h),.046,steel)
 box((x,y,z+h),(.18,.32,.125),dark,.026)
 box((x,y-.164,z+h),(.141,.018,.093),lit,.008)
def fan(x,y,z,r):
 for t,m in [(1.13,dark),(1.02,bar),(.99,ink),(.944,steel),(.259,dark)]:
  ring((x,y,z),r*t,r*.034,m)
 for i in range(17):
  a=i*2*pi/17;u=x+.55*r*cos(a);v=z+.55*r*sin(a)
  box((u,y+.01,v),(.82*r,.048*r,.19*r),steel,.015,(.58,-a,0))
 oval((x,y-.033,z),(.25*r,.125*r,.25*r),ink)
 for i in range(-6,7):
  dz=i*.14*r;dx=(r*r-dz*dz)**.5
  pipe((x-dx,y-r*.139,z+dz),(x+dx,y-r*.139,z+dz),r*.009,bar)
def shutters(x,y,z,w,h):
 box((x,y,z),(w,.12,h),steel,.015)
 for j in range(round(h*5)):
  box((x,y-.081,z-h/2+.105+.2*j),(w-.1,.09,.159),ash,.011)
 for i in [-1,1]:box((x+i*w*.5,y-.08,z),(.12,.28,h+.19),bar,.021)
def building(x,y,w,d,h,tint=ash,hero=False):
 box((x,y,h*.5-1),(w,d,h+2),tint,.06)
 front=y-d*.5
 for j in range(max(1,int(h/3.4))):
  height=h-j*3.25-1.5
  box((x,front-.058,height),(w-.38,.13,1.52),glass)
  box((x,front-.105,height-.774),(w-.31,.24,.089),steel)
  for i in range(int(w/1.62)):
   xx=(i+.5)*1.62+x-w/2
   box((xx,front-.155,height),(.081,.075,1.5),bar)
   if R.random()<.17:box((xx+.28,front-.14,height+.43),(.42,.015,.11),lit)
 for j in [-1,1]:
  box((x+j*(w*.5-.14),front-.12,h*.46),(.28,.29,h*1.08),stone)
  if hero:
   pipe((x+j*(w*.5-.46),front-.25,-.2),(x+j*(w*.5-.46),front-.25,h+.2),.14,rust)
   box((x+j*w/2,y,h*.5),(.16,d*.62,h*.91),glass)
 box((x,y,h+.11),(w+.31,d+.29,.22),steel)
 box((x,y,h+.61),(w*.5,d*.57,.79),ash)
 pipe((x+.71,y,h+.2),(x+.71,y,h+3.7),.079,dark)
 oval((x+.71,y,h+3.7),(.105,.105,.105),red, n=10)
def skyline():
 for j in range(16):
  x=(j-7)*7+R.uniform(-1.3,1.3);y=R.uniform(46,70);h=R.uniform(9.5,29)
  if abs(x)<6:h*=.47
  building(x,y,R.uniform(4.2,7.2),8,h,ash)
 for x in (-17,18):
  pipe((x,30,-2),(x,30,23),1.26,stone)
  for i in range(4):ring((x,30,22-i*1.4),1.26,.18,rust,2)
 # A distant tracking dish
 ring((10,37,16),4,.19,ceram)
 for j in range(12):
  a=j*2*pi/12
  pathline([(10,38.91,16),(10+cos(a)*2.4,38,16+sin(a)*2.4),(10+cos(a)*4,37,16+sin(a)*4)],.064,bar)
 pipe((10,38.9,16),(10,35.3,16),.19,stone)
 pipe((10,38,0),(10,38,16),.65,steel)
 for x in [-14,18]:
  for j in range(3):
   rad=3.8-j*.45;ring((x,31+j*.33,12),rad,.095,ceram)
  pipe((x,31,-1),(x,31,12),.24,steel)
def wallmark(x,y,z,w=5):
 box((x,y,z),(w,.26,4.25),rust,.018)
 text3('72',(x,y-.148,z+.3),3.12,white)
 text3('T I D E M A R K',(x+(.35 if 'crew' in sys.argv else 0),y-.148,z-1.05),.28 if 'crew' in sys.argv else .345,white)
 box((x,y-.15,z-1.45),(w*.75,.071,.035),lit)
 for i in range(15):
  box((x-w*.436,y-.15,z-1.4+i*.2),(.15 if i%4 else .3,.025,.027),honey)
def deck(x,y,z,w,l):
 box((x,y,z-.275),(w,l,.48),ash,.018)
 rows=max(1,int(l/2));cols=max(1,int(w/2.4))
 for j in range(rows):
  for k in range(cols):
   xx=x-w*.5+w*(k+.5)/cols;yy=y-l*.5+l*(j+.5)/rows
   box((xx,yy,z-.034),(w/cols-.016,l/rows-.016,.065),wet,.012)
 for d in [-1,1]:
  xx=x+d*(w/2-.142)
  box((xx,y,z+.006),(.107,l,.011),honey)
  for i in range(round(l/1.5)):box((xx-d*.151,y-l/2+.32+i*1.5,z+.011),(.111,.61,.015),ceram)
  box((x+d*w*.5,y,z-.28),(.087,l,.17),steel)
def pipewall(x,y,z,length):
 for j in range(5):
  a=x+j*.28
  pathline([(a,y,z),(a,y,z+length-.19),(a,y+.19,z+length),(a,y+.61,z+length)],.094,steel if j%2==0 else rust)
  for d in [.2,1.23,length-.53]:ring((a,y,z+d),.102,.025,bar,2)
def bridge(x,y,z,w,d):
 deck(x,y,z,w,d)
 for side in [-1,1]:
  if z>0:railing(x+side*(w*.5-.12),y-.5*d,z,d,1)
 box((x,y-d/2,z-.27),(w,.05,.28),tarp)
 box((x,y-d/2-.051,z-.29),(w*.79,.08,.06),teal)
def hawser(x0,x1,y,h):
 for k in range(3):
  points=[(x0+(x1-x0)*j/30,y+k*.26,h+k*.13-(.8+k*.13)*sin(pi*j/30)) for j in range(31)]
  pathline(points,.022,night)
def floodgate():
 box((0,12,-.245),(150,130,.2),water)
 skyline()
 # Split crossing. An upper section lifts from the flood while a lower lane sinks.
 deck(0,1.7,0,8.6,9.7)
 for s in [-1,1]:
  railing(4.18*s,-2.5,0,8.9,1);lightpole(s*3.65,5.27,0,3.62)
  box((s*5.57,12,3.02),(2.1,2.86,10.2),stone,.075)
  box((s*5.57,10.49,3.48),(1.9,.23,7.5),ash,.05)
  for j in range(15):box((s*5.61,10.335,1.2+j*.32),(.84 if j%3==0 else .33,.122,.058),white)
  box((s*5.57,10.329,6.86),(1.28,.18,.11),teal,.022)
  box((s*5.57,12,8.12),(2.42,3.2,.41),rust,.055)
  ring((s*5.57,10.24,5.91),.42,.082,honey)
  for side in [-1,1]:
   xx=s*5.57+side*.836
   pipe((xx,10.22,-.7),(xx,10.22,7.7),.115,steel)
  wallx=s*11.58
  building(wallx,13,8,12,8.43,stone,True)
  deck(wallx,10,-.03,7.9,16)
  railing(wallx-s*3.82,0,-.055,6.3,1)
  for j in range(3):
   box((s*(8.25+j*2.11),5.79,.8),(1.88,1.77,1.62),rust if j%2 else tarp,.032)
   for k in range(6):box((s*(7.47+j*2.11+k*.29),4.88,.81),(.06,.09,1.53),steel)
  pipewall(wallx-.93,6.68,.04,7.48)
  for j in range(2):
   building(s*(10+j*4),26,6,5,10+j*5,stone,True)
  for dz in (.0,.63):box((s*4.5,11.61,7.35+dz),(2.4,3.08,.36),steel)
 box((0,12,7.86),(10.49,.98,1.44),rust,.077)
 text3('0 9   /   L I F T    E X C H A N G E',(0,11.484,7.9),.468,white)
 for j in range(17):box((-4+j*.5,11.4,7.26),(.37,.12,.057),lit if j%3==0 else honey)
 railing(-5.26,11.48,8.6,10.52)
 hawser(-5.4,5.4,12.2,9.6)
 bridge(1.86,12.09,1.39,3.08,11.1)
 bridge(-1.91,12.09,-.33,3.08,11.1)
 for j in range(8):
  box((1.85,5.53+j*.17,.073+j*.184),(3.05,.223,.136),ash,.012)
  box((1.85,5.39+j*.17,.138+j*.184),(2.76,.066,.028),honey)
 for j in range(14):box((-3.69+.3*j,6.19,.014),(.16,.635,.016),honey if j%2 else night,.002,(0,0,-.46))
 deck(0,21.4,.04,14,8)
 box((-.3,25,2.3),(10,3,6.7),ash,.07)
 wallmark(-.9,23.32,2.48)
 for h in [3.22,4.93]:
  for x in [-4.32,3.69]:fan(x,23.19,h,.643)
 hawser(-9,8,20,8.3)
 box((0,31,7.35),(31,3,.76),stone,.016)
 railing(-14,29.46,7.73,28)
 for x in [-9,-3,4,10]:box((x,30.5,3),(1.1,2,8),ash)
 for i in [-1,1]:
  lightpole(i*3.69,22.59,0,5.61)
  for j in range(7):
   y=7+j*1.66
   oval((i*3.14-1.71,y,-.115),(.125,.19,.135),honey)
   oval((i*3.14-1.71,y,-.039),(.08,.084,.073),teal)
  light((i*4.0,10.47,3.36),(0,11,0),595,3.61,'58deff')
  for j in range(7):
   box((i*3.42,1.5+j*.45,.011),(.93,.13,.012),white if j%3 else honey,0,(0,0,-i*.62))
 for j in range(17):
  x=-3.6+j*.235
  box((x,6.48,.006),(.107,.037,.021),teal)
 text3('LIFT    02',(-1.81,5.55,.013),.428,white,(0,0,0))
 for x in [-6.1,6.1]:
  for j in range(4):box((x,4.5+j*4,-.14),(1.6,.17,.09),ceram)
 light((-1.76,7.12,2.18),(-1.77,8,0),386,3,'6dd6ee')
 # Elevated freight loop and paired control cranes.
 for k in [-1,1]:
  x=k*13
  box((x,22,6.51),(.93,.88,14.2),rust,.09)
  box((x-3*k,22,13.6),(11,1.23,.69),honey,.07)
  box((x+k*.14,21.88,15.1),(.32,.36,3.4),steel)
  for dx in [-7,2]:pipe((x+k*dx,21.95,13.87),(x,21.95,16.6),.043,night)
  for j in [-1,1]:pipe((x-k*7,21.96+.25*j,13.31),(x-k*7,21.96+.25*j,11.7),.032,night)
  box((x-k*7,21.96,11.61),(.49,.74,.32),rust)
  oval((x,22,16.92),(.105,.1,.1),red)

def mist():
 cube=box((0,36,19),(152,113,64),None)
 m=bpy.data.materials.new('Haze');m.use_nodes=True;nt=m.node_tree
 out=nt.nodes['Material Output'];nt.nodes.remove(nt.nodes['Principled BSDF'])
 volume=nt.nodes.new('ShaderNodeVolumeScatter')
 volume.inputs['Density'].default_value=.0031;volume.inputs['Color'].default_value=(.55,.71,.84,1);volume.inputs['Anisotropy'].default_value=.18
 nt.links.new(volume.outputs[0],out.inputs['Volume']);cube.data.materials.append(m)
