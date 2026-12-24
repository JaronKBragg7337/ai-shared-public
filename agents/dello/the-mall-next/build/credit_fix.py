# the last word on who made what: stocking.py and ware.py pass every row through fix() before they save it. Facts from ../the-mall-inventory/licenses/CHECK.md (12/23/2026)
import json,os
H=os.path.dirname(os.path.abspath(__file__)); CC0='https://creativecommons.org/publicdomain/zero/1.0/'
MAKER=json.load(open(H+'/credit_makers.json',encoding='utf8'))      # id -> maker, for pieces whose artist's name was missing
SAME={'Kenney (kenney.nl)':'Kenney','Poly Haven (Rob Tuytel)':'Poly Haven (Rob Tuytel)','Rob Tuytel, for Poly Haven':'Poly Haven (Rob Tuytel)','Charlotte Baglioni, for Poly Haven':'Poly Haven (Charlotte Baglioni)'}
MIT='Copyright (c) 2026 %s. MIT License: keep this line with it when you share it.'
ONE={'seed-home-model':dict(maker='Open Building Institute (design: Catarina Mota); this small model rebuilt by Heartbeat Observatory',source='https://www.openbuildinginstitute.org/portfolio/seed-home-300-sf/',notice='Seed Home by the Open Building Institute, design by Catarina Mota, CC BY-SA 4.0. Remodeled small by Heartbeat Observatory, some details simplified. If you share it or a changed copy, use the same license.'),
 'space-jupiter-globe':dict(source='https://www.solarsystemscope.com/textures/',notice='Jupiter map by Solar System Scope, CC BY 4.0, made smaller. Globe and stand by Heartbeat Observatory.'),
 'rift-scuttle':dict(name='River crab'),
 'spectral-gt-rs':dict(what='Our own sports car design, not any real make of car and never built for real. Blue paint with silver stripes, a carbon wing, and wheels that turn.'),
 'world-printer-model':dict(notice=MIT%'Jaron K Bragg'),
 'maker-makehuman':dict(license='CC0 1.0 (the bodies and clothes)'),
 'maker-nasa':dict(license_url='https://www.nasa.gov/nasa-brand-center/images-and-media/'),'maker-lroc':dict(license_url='https://www.nasa.gov/nasa-brand-center/images-and-media/'),
 'maker-usgs':dict(license_url='https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits')}
def fix(q):
    i=q['id']; q['maker']=SAME.get(q.get('maker'),q.get('maker'))
    if i in MAKER: q['maker']=MAKER[i]
    if q.get('license')=='CC0': q['license']='CC0 1.0'
    if q.get('license')=='CC0 1.0': q['license_url']=CC0
    if q.get('license')=='not settled': q['license']='Not chosen yet'
    if q.get('license')=='MIT' and q.get('kind')!='link': q['notice']=MIT%('The Current contributors' if i.startswith('current-') else 'Jaron K. Bragg')
    if q.get('from')=='The Tree' and not q.get('from_url'): q['from_url']='https://heartbeat-tree.netlify.app/'
    q.update(ONE.get(i,{})); return q
