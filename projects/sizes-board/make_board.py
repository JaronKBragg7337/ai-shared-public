import re,json
S='C:/Users/lilli/AppData/Local/Temp/claude/s/149369679599/scratchpad/stages/'
ns={}; exec(open(S+'build.py',encoding='utf-8').read(),ns); ns2={}; exec(open(S+'news.py',encoding='utf-8').read(),ns2)
base=open(S+'index.html',encoding='utf-8').read()
es=re.findall(r'<svg class="s" viewBox="0 0 358 168">(.*?)</svg>',base,re.S)
sym=re.search(r'<defs>(.*?)</defs>',base,re.S).group(1)
src=open(S+'build.py',encoding='utf-8').read()
# trim repeated decimals in the dot drawings
def tidy(s): return re.sub(r'(\d+\.\d)00\b',r'\1',s)
def block(x,y,w,n):
    c=int(w/2.9); R,rem=divmod(n,c); t=f'<g transform="translate({x:.1f} {y-(R-1)*2.9:.1f})"><rect width="{c*2.9:.1f}" height="{R*2.9:.1f}" fill="url(#dt)"/></g>'
    return t+(f'<g transform="translate({x:.1f} {y-R*2.9:.1f})"><rect width="{rem*2.9:.1f}" height="2.9" fill="url(#dt)"/></g>' if rem else '')
def slim(scene,cl): return re.sub(r'<g fill="#4a433b">.*?</g>',lambda m:''.join(block(*c) for c in cl),scene,count=1,flags=re.S)
assert sum(c[3] for c in ns['c3'])==500 and sum(c[3] for c in ns['c4'])==4700
ns['g3']=slim(ns['g3'],ns['c3']); ns['g4']=slim(ns['g4'],ns['c4'])
sym+='<pattern id="dt" width="2.9" height="2.9" patternUnits="userSpaceOnUse"><rect width="2.1" height="2.1" fill="#4a433b"/></pattern>'
V='0 0 358 168'
def sz(name,lines,scene,vb=V): return dict(name=name,lines=lines,scene=tidy(scene),vb=vb)
F=[
dict(id='news',name='News',icon='<path d="M5 6h20v18H5zM9 11h12M9 15h12M9 19h7"/>',pieces=['Find out what happened',"Check that it's true",'People who trust you'],
 sizes=[sz('One person',['<b>The Handbasket.</b> Marisa Kabas started it alone.','<b>Paying readers:</b> under 900 at the start of 2025. More than 4,000 by the end.','<b>Hard part:</b> no day off, and no one to catch your mistakes.'],ns2['n1']),
  sz('A tiny newsroom',['<b>Indiana Capital Chronicle.</b> Started with one editor and four reporters.','<b>Hard part:</b> choosing what you can\'t cover.'],ns2['n2']),
  sz('A real newsroom',['<b>Mirror Indy,</b> in Indianapolis. 22 people.','<b>Hard part:</b> paying 22 people every month.'],ns2['n3']),
  sz('The biggest',['<b>The Associated Press.</b> 263 offices, and roughly 3,700 people.','<b>Hard part:</b> one mistake lands everywhere at once.'],ns2['n4'])],
 have=[(1,'I put out news on a regular schedule'),(1,'I show where every story came from'),(1,'I fix my mistakes in public'),(1,'People come back for more'),(2,'I have a team, people or AIs'),(2,'We do our own reporting'),(2,'Readers, grants or ads help pay for it'),(2,'We have a lawyer we can call'),(3,'I pay a full-time staff'),(3,'An editor checks everything first'),(3,'We cover one place or subject better than anyone'),(4,'We have offices in other countries'),(4,'Other newsrooms pay to use our news')],
 between=[['Put up a corrections page, and use it.','Do one story nobody else has. Call someone, or show up.','Give people one reason to come back at the same time every day.','Get one reader or local business to help pay.'],['Pick a place or a subject and know it best.','Get money from more than one kind of source.','Hire an editor whose job is saying no.','Have a lawyer before you need one.'],['Put people in other cities, then other countries.','Sell your news to other newsrooms.','Check everything twice, because one mistake travels.','Stay trusted for decades.']],
 end=['Same three pieces at every size.',"The people change. Checking it's true never does."],
 src="The Handbasket: Marisa Kabas's year-end post. Capital Chronicle: its About page, the size it started at. Mirror Indy: May 2026 staff profile. AP: Report for America partner page; staff number is an outside estimate."),
dict(id='games',name='Games',icon='<path d="M9 9h16a6 6 0 0 1 0 13c-3 0-4-3-8-3s-5 3-8 3A6 6 0 0 1 9 9zM10 13v5M7.500 15.500h5M23 14v.1M26 17v.1"/>',pieces=['A fun idea','A way to build it','People who find it'],
 sizes=[sz('One person',['<b>Stardew Valley.</b> Eric Barone made it mostly by himself.','<b>Sold:</b> over 50 million copies.','<b>Hard part:</b> years of doing every job alone.'],ns['g1']),
  sz('A few friends',['<b>Hollow Knight,</b> by Team Cherry. A tiny office, and leftover lunches to save money.','<b>Sold:</b> about 15 million copies.','<b>Hard part:</b> money runs out before the game is done.'],ns['g2']),
  sz('A real studio',['<b>Baldur\'s Gate 3,</b> by Larian. More than 500 people in 7 studios.','<b>Hard part:</b> keeping 500 people on the same idea.'],ns['g3']),
  sz('The biggest',['<b>Grand Theft Auto VI,</b> by Rockstar. About 4,700 people in 12 offices.','<b>Hard part:</b> years of paychecks before one copy sells.'],ns['g4'],'0 -46 358 214')],
 have=[(1,'I have a game people can play'),(1,'I finished one and put it out'),(1,"Someone I don't know has played it"),(2,'I have a team, people or AIs'),(2,"It's on a store like Steam"),(2,'People have paid for it'),(2,'We can pay our bills for a year'),(3,'I pay a full-time team'),(3,'We have more than one game out'),(3,'We sold over 100,000 copies'),(4,'We have studios in several cities'),(4,'Millions of people play every month')],
 between=[['Let ten strangers play it, and watch where they quit.','Fix those spots before you add anything new.','Put up a store page and collect the people who want it.',"Get help with the job you're worst at."],['Save enough to pay everyone for a year.','Start the next game before the first one fades.','Hire someone whose whole job is keeping people organized.','Talk to your players every week.'],['Open studios in more than one city.','Run several games at once.','Spend big on telling people about it, not only on making it.','Keep thousands of jobs going for years between games.']],
 end=['Same three pieces at every size.',"The team gets bigger. The fun doesn't have to."],
 src='Pictures 3 and 4 use the same size dot for one worker. Stardew Valley: VGChartz, Feb 2026. Hollow Knight: Team Cherry via KitGuru and GamesRadar. Larian: its own job listing. Rockstar: 2026 press reports.'),
dict(id='email',name='Email',icon='<path d="M4 7h24v16H4zM4 8l12 9 12-9"/>',pieces=['A name','A computer always on','Trust'],
 sizes=[sz('One person',['<b>The computer:</b> one small box, or one you borrow.','<b>Mail for:</b> you and a handful of others.','<b>Hard part:</b> getting Gmail to trust your mail.'],es[0]),
  sz('The garage hobby',['<b>The computer:</b> a few used servers on a rack, with a fan to cool them.','<b>Mail for:</b> family, friends, a club, a small business or two.',"<b>Hard part:</b> it's all on you. Power goes out, mail stops."],es[1]),
  sz('A real email company',["<b>Like Fastmail.</b> They own the servers but rent the room, inside other people's data centers.",'<b>Mail for:</b> hundreds of thousands of customers.','<b>Hard part:</b> it has to stay up all day and night.'],es[2]),
  sz('Google',['<b>The computer:</b> giant campuses around the world. One is in Fort Wayne, Indiana: $2 billion, on about 890 acres.','<b>Mail for:</b> around 1.8 billion people.','<b>Hard part:</b> power, cooling and land.'],es[3])],
 have=[(1,'I have my own web name, like yourname.com'),(1,'I can get mail at that name'),(1,"I can send mail from it and it doesn't land in junk"),(2,'My mail runs on a computer I own'),(2,'Other people have mailboxes with me'),(2,'I keep a copy of everything somewhere else'),(2,'It stays up when my power goes out'),(3,'People pay me for email'),(3,'I have servers in more than one city'),(3,'Someone answers when customers need help'),(4,'I have my own data centers'),(4,'Millions of people use it')],
 between=[["Get your mail trusted. Three small records prove it's really you (they're called SPF, DKIM and DMARC).",'Move the mail to a computer you own, and keep the old way running until it works.','Give one family member a mailbox and see what breaks.','Add a battery backup and a second copy of everything.'],['Charge your first ten people.','Rent space in a real data center instead of your garage.','Write down who gets the call when it breaks.','Keep a second copy in another city.'],['Go from thousands of people to millions.','Build your own server rooms once renting costs more.','Hire teams just for spam and break-ins.','Line up power and land years ahead.']],
 end=['Same three pieces at every size.','Only the computer gets bigger.'],
 src="Fastmail: its own blog and 2026 press. Google Fort Wayne: Indiana IEDC, Site Selection, WISH-TV; whether Gmail runs there is not known. 1.8 billion is an outside estimate."),
dict(id='river',name='River power',icon='<path d="M3 10q5-6 10 0t10 0 8 0M3 19q5-6 10 0t10 0 8 0"/>',pieces=['Moving water','Something that spins','Spin into power'],
 sizes=[sz('One person',['<b>The machine:</b> a small turbine on a rope, like the WaterLily. You drop it in a fast river.','<b>Makes:</b> up to 15 watts. It charges a phone.','<b>Hard part:</b> slow water gives you almost nothing.'],ns['r1']),
  sz('The backyard creek',['<b>The machine:</b> one wheel or turbine where the water drops.','<b>Makes:</b> about 10,000 watts if the creek is good. Enough for a large home.','<b>Hard part:</b> you need the right creek, permits, and a plan for ice and floods.'],ns['r2']),
  sz('A real power company',['<b>In Indiana:</b> the Norway and Oakdale dams near Monticello, running since 1923 and 1925.','<b>Makes:</b> 16.4 million watts together.','<b>Hard part:</b> keeping an old dam safe in a big flood.'],ns['r3']),
  sz('The biggest in the US',['<b>Grand Coulee Dam,</b> Washington State.','<b>Makes:</b> 6.8 billion watts.',"<b>Hard part:</b> it changes a whole river. Salmon can't swim past it."],ns['r4'])],
 have=[(1,'I have a small wheel or turbine that spins in water'),(1,'I made it light or charge something'),(2,'I can use land with a creek that drops'),(2,'I measured the drop and the gallons a minute'),(2,'I have the permits'),(2,'It powers something in my home'),(3,'I sell power'),(3,'I have a license to run a dam'),(3,'I have a crew'),(4,'I run one of the biggest dams in the country')],
 between=[['Find a creek that really drops, and ask whose land it is.','Measure it. Feet it falls × gallons a minute ÷ 10 = watts.','Ask the state about permits before you touch the water.','Build a small wheel first and see how many watts you really get.'],['Find out if your local power company will buy your extra.','Get the federal license bigger projects need.','Hire engineers and a crew.','Plan for floods before you plan for power.'],['Years of studies and public hearings.','Billions of dollars, usually from a government.','Work with everyone the river touches: towns, farms, tribes and fish.','Build the lines that carry power to where people live.']],
 end=['Same three pieces at every size.','What grows is how much water falls, and how far.'],
 src='WaterLily: maker figures reported by EEPower. 10 kilowatts and the watts rule: US Department of Energy. Norway and Oakdale: NIPSCO, State of Indiana, FERC. Grand Coulee: US Bureau of Reclamation; salmon: Northwest Power and Conservation Council.')]
for f in F: f['have']=[dict(s=a,t=b) for a,b in f['have']]
open(S+'board/fields.js','w',encoding='utf-8',newline='\n').write('// Made by projects/sizes-board/make_board.py. One field per entry: four sizes, what you need for each, and what is between them.\nexport const SYMBOLS = '+json.dumps(tidy(sym),ensure_ascii=False)+';\nexport const FIELDS = '+json.dumps(F,ensure_ascii=False,indent=1)+';\n')
print({f['id']:[len(x['scene']) for x in f['sizes']] for f in F})
