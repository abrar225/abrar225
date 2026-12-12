"""Regenerate the Mixtape artwork. Run python3 assets/mixtape/make.py."""
from pathlib import Path
from urllib.request import Request,urlopen
from datetime import date,timedelta
from collections import Counter
from html import escape
import base64,json,re,math
root=Path(__file__).resolve().parent
def get(url):
    with urlopen(Request(url,headers={'User-Agent':'abrar225-mixtape'}),timeout=30) as res:
        return res.read()
def data(key,url):
    return (root/key).read_bytes() if (root/key).exists() else get(url)
repos=json.loads(data('public','https://api.github.com/users/abrar225/repos?per_page=100'))
user=json.loads(data('user','https://api.github.com/users/abrar225'))
avatar=base64.b64encode(data('avatar','https://avatars.githubusercontent.com/u/84306460?v=4&s=160')).decode()
heat=data('heat','https://github.com/users/abrar225/contributions').decode()
tips=dict(re.findall(r'<tool-tip[^>]*for="(contribution-day-component-[\d-]+)"[^>]*>([^<]*)',heat))
days={date.fromisoformat(d):int(tips[k].split()[0].replace(',','').replace('No','0')) for d,k in re.findall(r'data-date="([\d-]+)"[^>]+id="(contribution-day-component-[\d-]+)"',heat) if k in tips}
end=max(days)
counts=[days[end-timedelta(days=n)] for n in reversed(range(364))]
weeks=[sum(counts[n:n+7]) for n in range(0,364,7)]
longest=now=0
for v in counts:
    now=now+1 if v else 0
    longest=max(now,longest)
R={x['name']:x for x in repos if not x['private']}
tracks=['FIXO_CLI','packetlark','FixoFlow','PlayBook','KnackHound','Framecast-Studio','Abrar-Akhunji','FH-Connect']
summaries=['Terminal coding assistant · fork','Build, send and inspect API requests','Offline dictation on desktop','Interactive motion design studies','Search tools and skills for AI agents','Record and broadcast on macOS']
langs=Counter(x['language'] for x in R.values() if not x['fork'] and x['name']!='abrar225' and x['language'])
colors={'Python':'#377aaa','TypeScript':'#2775c8','JavaScript':'#bf9b11','HTML':'#e4532a','CSS':'#7444a6','Swift':'#fc553f','Jupyter Notebook':'#df7928','PHP':'#7367ae'}
ink='#1a2029';cream='#f4ecd9';gold='#f4e363';white='#f5f6ef';gray='#9fa7ac';green='#8ede89'
def start(h):
    global art
    art=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="920" height="{h}" viewBox="0 0 920 {h}"><style>text{{font-family:Arial,Helvetica,sans-serif}}.m{{font-family:monospace;letter-spacing:1px}}@media(prefers-reduced-motion:no-preference){{.wheel{{animation:spin 5s linear infinite}}.vu{{animation:beat 1.6s ease-in-out infinite alternate}}@keyframes spin{{to{{transform:rotate(360deg)}}}}@keyframes beat{{0%,100%{{opacity:1}}50%{{opacity:.58}}}}}}</style>']
def save(name):
    (root/(name+'.svg')).write_text(''.join(art)+'</svg>\n')
def box(x,y,w,h,c,r=0,ext=''):
    art.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}" {ext}/>')
def circ(x,y,r,c):
    art.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def txt(x,y,s,size=16,c=ink,b=400,m=False,a='start'):
    if str(s).startswith('★ '):
        art.append(f'<path fill="{c}" transform="translate({x-25} {y-6})" d="M0 -7 L2 -2 7 -2 3 1 4 6 0 3 -4 6 -3 1 -7 -2 -2 -2Z"/>')
        s=s[2:]
    art.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{b}" class="{"m" if m else "s"}" text-anchor="{a}">{escape(str(s))}</text>')
def portrait(x,y,r):
    circ(x,y,r+3,'#beaa36')
    art.append(f'<clipPath id="face"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><image x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" clip-path="url(#face)" xlink:href="data:image/jpeg;base64,{avatar}"/>')
def panel(y,h,title,side=''):
    box(0,y,920,h,cream,14);box(0,y,920,38,gold,14);box(0,y+18,920,20,gold)
    txt(34,y+26,title,15,ink,700,True)
    if side:txt(884,y+26,side,13,ink,600,True,'end')
def chip(x,y,lang):
    box(x,y-15,18,18,colors.get(lang,'#437887'),4)
    txt(x+9,y-2,{'Python':'Py','JavaScript':'JS','TypeScript':'TS','HTML':'<>','Swift':'S'}.get(lang,lang[:1]),10,white,700,False,'middle')
start(458)
art.append('<linearGradient id="bg" x2="0.7" y2="1"><stop stop-color="#19231f"/><stop offset="1" stop-color="#0b1016"/></linearGradient>')
box(0,0,920,458,'url(#bg)',18)
box(36,36,444,282,'#222831',19);box(44,44,428,266,'#20242c',15,'stroke="#353b40" stroke-width="2"')
for x in (56,460):
    for y in (56,296):
        circ(x,y,5,'#11161a');box(x-3,y-1,6,2,'#52555a')
box(65,62,386,156,cream,9);box(65,62,386,28,gold,8);box(65,80,386,10,gold)
txt(81,81,'SIDE A  /  DEVELOPER MIX',13,ink,700,True)
txt(82,125,'Abrar Akhunji',26,ink,800);txt(83,148,'Greatest hits, '+str(end.year),15)
portrait(408,128,27)
box(126,159,264,49,'#15181c',25);box(193,172,130,22,'#473a31',5)
for x in range(201,322,15):box(x,178,1,10,'#997363')
for x in (158,358):
    circ(x,183,21,'#473930');circ(x,183,15,'#dad1be');circ(x,183,10,'#14171b')
    art.append(f'<g transform="translate({x} 183)"><g class="wheel">')
    for i in range(6):box(-2,-16,4,8,'#24232a',1,f'transform="rotate({60*i})"')
    art.append('</g></g>')
txt(76,244,'NOW PLAYING',13,green,700,True);txt(76,269,'FIXO_CLI',17,white,700);txt(442,269,'TypeScript  /  Fork',13,gray,400,True,'end')
box(76,280,366,4,'#424952',2);box(76,280,94,4,gold,2)
for x in (111,203,313,405):circ(x,299,6,'#111518')
txt(526,56,'TRACKLIST',14,green,700,True);txt(880,56,'STARS',12,gray,600,True,'end')
for i,n in enumerate(tracks):
    y=93+i*30
    if i==0:
        box(504,y-13,3,12,gold);box(510,y-13,3,12,gold)
    txt(526,y,f'{i+1:02}',14,gold if not i else gray,600,True)
    chip(558,y,R[n]['language']);txt(591,y,n,17,white,700)
    txt(880,y,'★ '+str(R[n]['stargazers_count']),14,gray,500,False,'end')
for i,v in enumerate(weeks):
    h=4+round(69*v/max(weeks))
    box(39+i*16.25,403-h,13,h,gold if v==max(weeks) else '#b3a349',1,f'class="vu" style="animation-delay:-{i%7*.21:.2f}s"')
txt(39,430,f'52 WEEKS  /  {sum(counts):,} CONTRIBUTIONS',13,gray,600,True)
txt(882,430,end.strftime('%d %b %Y').upper(),13,gray,600,True,'end')
save('side-a')
start(246);panel(0,246,'LINER NOTES','ABRAR225  /  VOL. 01')
txt(36,91,'Abrar Akhunji',31,ink,800)
txt(36,130,'I build tools for offline speech, API testing and AI agents.',19)
txt(36,158,'I also write rap. This is my developer mixtape.',19)
txt(36,210,f"{user['followers']} followers   /   {len(R)} public repos   /   {sum(x['stargazers_count'] for x in R.values())} stars",15,'#585446',500,True)
portrait(808,142,66);save('notes')
start(386);panel(0,386,'SIDE B  /  THE TRACKS','06 CUTS')
for i,n in enumerate(tracks[:6]):
    y=88+i*52
    txt(36,y,f'{i+1:02}',15,'#655e50',500,True);chip(76,y,R[n]["language"])
    txt(108,y,n,19,ink,700);txt(343,y,summaries[i],17,'#494439')
    txt(880,y,'★ '+str(R[n]['stargazers_count']),16,'#806212',600,False,'end')
    if i<5:box(36,y+20,848,1,'#dcd1b9')
save('tracks')
start(616);panel(0,308,'STACK','PRIMARY LANGUAGE  /  PUBLIC ORIGINALS')
for i,(l,v) in enumerate(langs.most_common(5)):
    y=93+i*43;chip(35,y,l);txt(65,y,l,18,ink,700)
    pct=v/sum(langs.values())
    for j in range(25):box(269+j*22,y-16,18,19,colors.get(l,ink) if j<round(pct*25) else '#dfd5be',1)
    txt(883,y,f'{pct:.0%}',16,ink,700,True,'end')
panel(328,288,'EQUALIZER  /  26 WEEKS','GITHUB ACTIVITY')
for i,v in enumerate(weeks[-26:]):
    h=5+round(126*v/max(weeks[-26:]))
    box(40+i*18,556-h,14,h,'#ad9838' if v==max(weeks[-26:]) else '#efda57',1)
txt(40,585,'WEEKLY CONTRIBUTIONS',13,'#696047',600,True)
for i,(label,val) in enumerate([('CURRENT STREAK',str(now)+' days'),('LONGEST IN 52 WEEKS',str(longest)+' days'),('52-WEEK TOTAL',f'{sum(counts):,}')]):
    txt(588,402+i*69,label,13,'#655944',600,True);txt(588,431+i*69,val,25,ink,800)
save('levels')
