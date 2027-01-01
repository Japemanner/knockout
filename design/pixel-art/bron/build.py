import json,os,sys
HIER=os.path.dirname(os.path.abspath(__file__))
UIT=HIER+'/uit'
ROOT=UIT+'/project'; os.makedirs(ROOT,exist_ok=True); os.makedirs(UIT+'/prev',exist_ok=True)
U=json.load(open(HIER+'/urls.json')) if os.path.exists(HIER+'/urls.json') else {}
IC={
'home':["....##.....","...####....","..######...",".########..","##########.",".########..",".##....##..",".##....##..",".##.##.##..",".##.##.##.."],
'bord':["###.###.###","#.#.#.#.#.#","#.#.#.#.###","#.#.###....","###.....###","....###.#.#","###.#.#.#.#","#.#.#.#.#.#","#.#.###.###","###........"],
'uren':["...#####...","..#.....#..",".#...#...#.","#....#....#","#....#....#","#....###..#","#.........#",".#.......#.","..#.....#..","...#####..."],
'km':["...........","..######...",".##..#.##..",".#...#..#..","###########","###########","##.#####.##",".###...###.","..#.....#..","..........."],
'content':["...#####...","..#.....#..",".#..#....#.",".#.#.....#.",".#.......#.","..#.....#..","...#...#...","...#####...","...........","...#####..."],
'menu':["###########","###########","...........","...........","###########","###########","...........","...........","###########","###########"],
'star':[".....#.....","....###....","....###....","###########",".#########.","..#######..","...#####...","..#######..","..###.###..",".##.....##."],
'plus':["....##....","....##....","....##....","....##....","##########","##########","....##....","....##....","....##....","....##...."],
}
def ic(n,s=2,c=None):
    b=IC[n]; w=len(b[0]); h=len(b); p=''
    for y,r in enumerate(b):
        x=0
        while x<w:
            if r[x]=='#':
                e=x
                while e<w and r[e]=='#': e+=1
                p+=f'M{x} {y}h{e-x}v1h-{e-x}z'; x=e
            else: x+=1
    return f'<svg aria-hidden="true" width="{w*s}" height="{h*s}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges" style="flex-shrink: 0; fill: {c or "currentColor"}"><path d="{p}"></path></svg>'
def im(n,w,h,alt='',st=''):
    return f'<img src="@@{n}@@" alt="{alt}" style="display: block; width: {w}px; height: {h}px; image-rendering: pixelated; {st}">'
def page(fn,title,font,css,root,body):
    fl=f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{font}&display=swap">'
    html=f'''<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{fl}
<style>
body{{margin:0}}
a{{color:inherit;text-decoration:none}}a:hover{{color:inherit}}
button{{font:inherit;color:inherit;border:0;margin:0;cursor:pointer}}
{css}
</style>
</helmet>
<div style="position: relative; width: 390px; height: 844px; box-sizing: border-box; overflow: hidden; display: flex; flex-direction: column; {root}">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":844}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
    import re
    open(f'{ROOT}/{fn}','w').write(re.sub(r'@@(.+?)@@',lambda m:U.get(m[1],'MISSING'),html))
    p=re.sub(r'@@(.+?)@@',lambda m:f'{HIER}/art/{m[1]}.png',html).replace('<x-dc>','').replace('</x-dc>','').replace('<helmet>','').replace('</helmet>','')
    open(f'{UIT}/prev/{fn}.html','w').write(p)
PR=['Offerte versturen','Workflow testen','Blog afmaken']
ST=[('Demo voorbereiden','Klanten','Doing'),('Factuur nakijken','Administratie','Backlog'),('Reactie op voorstel','Klanten','Waiting')]
CL=[('Klant A','week','24','32',75,'8 uur te gaan'),('Klant B','maand','42','40',105,'Target bereikt'),('Klant C','totaal','18','60',30,'42 uur te gaan')]
def nav(act,H,U_,wrap,item,on,off,iconscale=2):
    o=''
    for k,l,href in (('home','Home',H),('bord','Borden',None),('uren','Uren',U_),('km','Km',None),('content','Content',None)):
        s=item+(on if k==act else off); inner=ic(k,iconscale)+f'<span>{l}</span>'
        o+= f'<a href="{href}" style="{s}">{inner}</a>' if href else f'<button type="button" style="{s}">{inner}</button>'
    return f'<nav aria-label="Hoofdmenu" style="{wrap}">{o}</nav>'
IT='flex: 1 1 0; min-width: 0; min-height: 56px; padding: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; '

# ===== A ARCADE =====
AF='family=Press+Start+2P&family=VT323'; P2="font-family: 'Press Start 2P', monospace; "; V="font-family: VT323, monospace; "
AR='background: #0b0b1e; color: #ffffff; '+V+'font-size: 22px; line-height: 1;'
def ahead(): return f'''<header style="height: 56px; padding: 0 8px 0 16px; display: flex; align-items: center; gap: 10px; background: #000000; flex-shrink: 0">{im('a-glove',40,40)}<span style="{P2}font-size: 16px; color: #ffc21a; flex: 1">KNOCKOUT</span><button type="button" aria-label="Menu openen" style="width: 48px; height: 48px; background: none; display: flex; align-items: center; justify-content: center">{ic('menu',2)}</button></header>'''
def anav(a): return nav(a,'Main.dc.html','ArcadeUren.dc.html','margin-top: auto; display: flex; background: #000000; border-top: 3px solid #ff3b3b; padding: 6px 6px 10px; flex-shrink: 0; '+P2+'font-size: 9px',IT,'color: #ffc21a','background: none; color: #b9b9d6')
rows=''.join(f'''<li style="display: flex; align-items: center; gap: 12px; height: 52px; padding: 0 12px; background: #1b1b46"><span style="{P2}font-size: 10px; color: #ffc21a">R{i+1}</span><span style="font-size: 24px">{t}</span></li>''' for i,t in enumerate(PR))
stars=''.join(f'''<li style="display: flex; align-items: center; gap: 12px; height: 52px; border-bottom: 3px dotted #3a3a7a">{ic('star',2,'#ffc21a')}<span style="font-size: 24px; flex: 1">{t}</span><span style="{P2}font-size: 10px; color: {c}">{k.upper()}</span></li>''' for (t,b,k),c in zip(ST,['#8af0a8','#9cc4ff','#ffb0a8']))
UL='list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; '
page('Main.dc.html','Arcade: Command Center',AF,'',AR,ahead()+f'''
<div style="position: relative; height: 276px; flex-shrink: 0">{im('a-ring',390,276,'Twee boksers in de ring')}
<h1 style="margin: 0; position: absolute; left: 0; right: 0; top: 24px; text-align: center; {P2}font-size: 14px; line-height: 22px; font-weight: 400; color: #ffffff; text-shadow: 3px 3px 0 #000000, -3px 0 0 #000000, 0 -3px 0 #000000, 3px 0 0 #000000, 0 3px 0 #000000">WELKOM TERUG, JAAP</h1></div>
<section style="padding: 16px 16px 0; display: flex; flex-direction: column; gap: 10px"><div style="display: flex; align-items: center; justify-content: space-between"><h2 style="margin: 0; {P2}font-size: 11px; font-weight: 400; color: #ff7a6e">TOP 3 PRIORITEITEN</h2><button type="button" style="{P2}font-size: 9px; min-height: 44px; margin: -10px 0; padding: 0 12px; background: #d8232f; box-shadow: inset -3px -3px 0 #8a0f1c, inset 3px 3px 0 #ff6a5a">OPSLAAN</button></div><ol style="{UL}gap: 6px">{rows}</ol></section>
<section style="padding: 18px 16px 0"><h2 style="margin: 0 0 4px; {P2}font-size: 11px; font-weight: 400; color: #ff7a6e">GESTERDE ITEMS</h2><ul style="{UL}">{stars}</ul></section>'''+anav('home'))
def seg(p,c):
    n=round(min(p,100)/5); return '<div style="display: grid; grid-template-columns: repeat(20, minmax(0, 1fr)); gap: 3px; height: 18px; padding: 3px; background: #000000; box-shadow: 0 0 0 3px #ffffff" aria-hidden="true">'+''.join(f'<span style="background: {c if i<n else "#2a2a5a"}"></span>' for i in range(20))+'</div>'
f=''
for i,((n,l,a,b,p,t),c) in enumerate(zip(CL,['#ffc21a','#22d468','#ff3b3b'])):
    c2=['#ffc21a','#8af0a8','#ff8a80'][i]
    f+=f'''<li style="display: flex; gap: 15px; align-items: center">{im(f'a-k{i+1}',88,88,'','box-shadow: 0 0 0 3px #ffffff; flex-shrink: 0')}<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 10px"><div style="display: flex; justify-content: space-between; align-items: baseline"><span style="{P2}font-size: 11px">{n.upper()}</span><span style="font-size: 20px; color: #b9b9d6">per {l}</span></div>{seg(p,c)}<div style="display: flex; justify-content: space-between; align-items: baseline"><span style="{P2}font-size: 11px; color: {c2}">{a}/{b}</span><span style="font-size: 20px">{'K.O.! '+t if p>=100 else t}</span></div></div></li>'''.replace('per totaal','totaal')
page('ArcadeUren.dc.html','Arcade: Uren',AF,'',AR,ahead()+f'''
<h1 style="margin: 22px 16px 0; {P2}font-size: 16px; font-weight: 400">URENREGISTRATIE</h1>
<section aria-label="Totale omzet" style="margin: 18px 16px 0; padding: 14px 16px; background: #000000; box-shadow: inset 0 0 0 3px #3b7bff; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px"><div style="display: flex; flex-direction: column; gap: 10px"><span style="color: #9cc4ff">Omzet deze week</span><span style="{P2}font-size: 18px; color: #ffc21a">€3.240</span></div><div style="display: flex; flex-direction: column; gap: 10px"><span style="color: #9cc4ff">Deze maand</span><span style="{P2}font-size: 18px; color: #ffc21a">€11.880</span></div></section>
<ul style="{UL}gap: 32px; padding: 34px 19px 0">{f}</ul>
<section style="margin: 34px 16px 0; padding: 0 0 0 14px; height: 52px; background: #1b1b46; display: flex; align-items: center; gap: 12px"><span style="{P2}font-size: 10px; color: #8af0a8">LOOPT</span><span style="flex: 1; font-size: 22px">Klant A sinds 09:15</span><button type="button" style="{P2}font-size: 10px; height: 52px; padding: 0 14px; background: #3a3a8a">STOP</button></section>
<button type="button" style="margin: 16px 16px 0; height: 58px; {P2}font-size: 13px; background: #d8232f; box-shadow: inset -3px -3px 0 #8a0f1c, inset 3px 3px 0 #ff6a5a">UREN SCHRIJVEN</button>'''+anav('uren'))

# ===== B 1-BIT =====
BF='family=DotGothic16&family=Silkscreen:wght@400;700'; SK="font-family: Silkscreen, monospace; "
BC='.dk{background:url(@@b-d25@@) 0 0/16px 16px}.f1{background:url(@@b-d50@@) 0 0/16px 16px}.f2{background:url(@@b-d25@@) 0 0/16px 16px}'
BR="background-color: #ffffff; color: #000000; font-family: DotGothic16, sans-serif; font-size: 16px; line-height: 1.2;"
def win(t,body,st='',h='h2'):
    line='<span aria-hidden="true" style="flex: 1; height: 14px; background: repeating-linear-gradient(#000000 0 2px, #ffffff 2px 4px)"></span>'
    return f'''<section style="background: #ffffff; border: 2px solid #000000; box-shadow: 4px 4px 0 #000000; {st}"><div style="height: 30px; padding: 0 6px; border-bottom: 2px solid #000000; display: flex; align-items: center; gap: 8px"><span aria-hidden="true" style="width: 12px; height: 12px; border: 2px solid #000000; flex-shrink: 0"></span>{line}<{h} style="margin: 0; {SK}font-size: 14px; font-weight: 700; white-space: nowrap">{t}</{h}>{line}</div>{body}</section>'''
def bhead(): return f'''<header style="position: relative; height: 46px; background: #ffffff; border-bottom: 2px solid #000000; padding: 0 2px 0 16px; display: flex; align-items: center; {SK}font-size: 16px; font-weight: 700; flex-shrink: 0"><span style="flex: 1">Knockout</span><button type="button" style="height: 44px; padding: 0 14px; background: none; display: flex; align-items: center; gap: 8px; font-weight: 400">Menu {ic('menu',1)}</button></header>'''
def bnav(a): return nav(a,'EenBit.dc.html','EenBitUren.dc.html','margin-top: auto; display: flex; gap: 4px; background: #ffffff; border-top: 2px solid #000000; padding: 6px 6px 12px; flex-shrink: 0; position: relative; '+SK+'font-size: 12px',IT,'background: #000000; color: #ffffff','background: #ffffff; color: #000000')
BTN='border: 2px solid #000000; background: #ffffff; box-shadow: 2px 2px 0 #000000; min-height: 44px; '+SK+'font-size: 13px; '
rows=''.join(f'''<li style="display: flex; align-items: center; gap: 10px; height: 44px; {'border-bottom: 2px dotted #000000' if i<2 else ''}"><span aria-hidden="true" style="width: 14px; height: 14px; border: 2px solid #000000"></span><span style="{SK}font-size: 14px">{i+1}</span><span>{t}</span></li>''' for i,t in enumerate(PR))
stars=''.join(f'''<li style="display: flex; align-items: center; gap: 10px; height: 48px; padding: 0 12px; {'background: #000000; color: #ffffff' if i==0 else ''}">{ic('star',1)}<span style="flex: 1">{t}</span><span style="{SK}font-size: 13px">{k}</span></li>''' for i,(t,b,k) in enumerate(ST))
page('EenBit.dc.html','1-bit: Command Center',BF,BC,BR,'<div class="dk" style="position: absolute; inset: 0"></div>'+bhead()+f'''
<div style="position: relative; flex: 1; padding: 16px 16px 0">
{win('Welkom terug, Jaap',im('b-glove',342,200,'Bokshandschoen in zwart-witraster'),'width: 342px','h1')}
{win('Top 3 prioriteiten',f'<ol style="{UL}padding: 4px 12px 0">{rows}</ol><div style="display: flex; justify-content: flex-end; padding: 4px 14px 12px"><button type="button" style="{BTN}padding: 0 18px">Opslaan</button></div>','margin: -10px -2px 0 18px; position: relative')}
{win('Gesterde items',f'<ul style="{UL}padding: 6px 0">{stars}</ul>','margin: 16px 14px 0 0; position: relative')}
</div>'''+bnav('home'))
cl=''
for i,(n,l,a,b,p,t) in enumerate(CL):
    fill=['class="f1"','style="background: #000000; ','class="f2"'][i]; w=min(p,100)
    bar=f'<div {fill} style="width: {w}%; height: 100%; border-right: 2px solid #000000"></div>' if i!=1 else '<div style="width: 100%; height: 100%; background: #000000"></div>'
    cl+=f'''<li style="padding: 7px 12px; {'border-bottom: 2px solid #000000' if i<2 else ''}; display: flex; flex-direction: column; gap: 6px"><div style="display: flex; align-items: baseline; gap: 8px"><span style="{SK}font-size: 14px; font-weight: 700">{n}</span><span style="flex: 1">{l}</span><span style="{SK}font-size: 16px">{a}/{b}</span></div><div aria-hidden="true" style="height: 14px; border: 2px solid #000000; background: #ffffff">{bar}</div><div style="display: flex; justify-content: space-between"><span>{p}%</span><span>{t}</span></div></li>'''
page('EenBitUren.dc.html','1-bit: Uren',BF,BC,BR,'<div class="dk" style="position: absolute; inset: 0"></div>'+bhead()+f'''
<div style="position: relative; flex: 1; padding: 14px 16px 0">
<h1 style="margin: 0 0 12px; display: inline-block; background: #ffffff; border: 2px solid #000000; padding: 4px 10px; {SK}font-size: 18px; font-weight: 700; line-height: 1.2">Urenregistratie</h1>
{win('Loopt nu',f'<div style="display: flex; align-items: center; gap: 16px; padding: 5px 14px 5px 10px">{im("b-watch",96,96,"Stopwatch")}<div style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="{SK}font-size: 18px; font-weight: 700">Klant A</span><span>sinds 09:15</span><button type="button" style="{BTN}margin-top: 2px">Stop</button></div></div>')}
{win('Totale omzet',f'<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr))"><div style="padding: 8px 12px; border-right: 2px solid #000000">Deze week<div style="{SK}font-size: 22px">€3.240</div></div><div style="padding: 8px 12px">Deze maand<div style="{SK}font-size: 22px">€11.880</div></div></div>','margin-top: 14px')}
{win('Opdrachtgevers',f'<ul style="{UL}">{cl}</ul>','margin-top: 14px')}
<button type="button" style="{BTN}width: 100%; margin-top: 16px; background: #000000; color: #ffffff; box-shadow: 0 0 0 2px #ffffff, 0 0 0 4px #000000; font-size: 16px">Uren schrijven</button>
</div>'''+bnav('uren'))

# ===== C DORP =====
CF='family=Pixelify+Sans:wght@600;700&family=Jersey+20'
CC='.pn{border:16px solid transparent;border-image:url(@@c-frame@@) 16 fill/16px stretch;image-rendering:pixelated}'
CR="background: #58a83e; color: #3a1e14; font-family: 'Jersey 20', sans-serif; font-size: 20px; line-height: 1.2;"
def chead(t,h1): return f'''<div style="position: absolute; left: 12px; right: 12px; top: 12px; display: flex; align-items: center; justify-content: space-between"><h1 style="margin: 0; height: 44px; display: flex; align-items: center; padding: 0 16px; background: #fbe9c0; box-shadow: inset 0 0 0 2px #b9743c, 0 0 0 2px #3a1e14, 0 4px 0 2px #3a1e14; font-family: 'Pixelify Sans', sans-serif; font-size: 20px; font-weight: 600">{t}</h1><button type="button" aria-label="Menu openen" style="width: 46px; height: 44px; background: #b9743c; color: #fff3d6; box-shadow: inset 2px 2px 0 #f0b878, 0 0 0 2px #3a1e14, 0 4px 0 2px #3a1e14; display: flex; align-items: center; justify-content: center">{ic('menu',2)}</button></div>'''
def cnav(a): return nav(a,'Dorp.dc.html','DorpUren.dc.html','margin-top: auto; display: flex; gap: 6px; background: #7a4524; box-shadow: inset 0 2px 0 #3a1e14, inset 0 4px 0 #dc9a58; padding: 12px 10px 12px; flex-shrink: 0; font-size: 17px',IT,'background: #ffd75a; color: #3a1e14; box-shadow: 0 0 0 2px #3a1e14, inset 0 0 0 2px #fff3b0','background: #5a3220; color: #fbe9c0; box-shadow: 0 0 0 2px #3a1e14')
CB='background: #c42a34; color: #ffffff; box-shadow: inset 2px 2px 0 #ff8a7a, inset -2px -2px 0 #7a1526, 0 0 0 2px #3a1e14; '
PX="font-family: 'Pixelify Sans', sans-serif; "
H2=PX+'margin: 0; font-size: 20px; font-weight: 700'
rows=''.join(f'''<li style="display: flex; align-items: center; gap: 10px; height: 46px; {'border-bottom: 2px solid #e6cb92' if i<2 else ''}"><span style="width: 24px; height: 24px; background: {c}; color: #3a1e14; display: flex; align-items: center; justify-content: center; font-size: 21px">{i+1}</span><span style="font-size: 22px">{t}</span></li>''' for i,(t,c) in enumerate(zip(PR,['#ffc83d','#cfd6de','#e2a06a'])))
stars=''.join(f'''<li style="display: flex; align-items: center; gap: 10px; height: 48px; {'border-bottom: 2px solid #e6cb92' if i<2 else ''}">{ic('star',2,'#d98a00')}<span style="flex: 1; font-size: 22px">{t}</span><span style="background: {c}; padding: 3px 8px; font-size: 18px">{k}</span></li>''' for i,((t,b,k),c) in enumerate(zip(ST,['#a8dc7a','#f0cf8c','#a9d5ea'])))
page('Dorp.dc.html','16-bit dorp: Command Center',CF,CC,CR,f'''
<div style="position: relative; height: 256px; flex-shrink: 0">{im('c-dorp',390,256,'Boksschool in een dorp, met bokser en stootzak')}{chead('Welkom terug, Jaap',1)}</div>
<div style="flex: 1; padding: 0 10px; display: flex; flex-direction: column; justify-content: space-evenly">
<section class="pn" style="padding: 0 6px 2px"><div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 4px"><h2 style="{H2}">Top 3 prioriteiten</h2><button type="button" style="{CB}min-height: 44px; padding: 0 14px; font-size: 20px">Opslaan</button></div><ol style="{UL}">{rows}</ol></section>
<section class="pn" style="padding: 2px 6px 0"><h2 style="{H2}">Gesterde items</h2><ul style="{UL}">{stars}</ul></section></div>'''+cnav('home'))
cl=''
for i,((n,l,a,b,p,t),pl,c) in enumerate(zip(CL,[2,3,1],['#55ab4c','#f08a24','#55ab4c'])):
    cl+=f'''<li style="display: flex; align-items: center; gap: 10px; padding: 8px 0; {'border-bottom: 2px solid #e6cb92' if i<2 else ''}">{im(f'c-plant{pl}',48,48)}<div style="flex: 1; display: flex; flex-direction: column; gap: 4px"><div style="display: flex; align-items: baseline; gap: 8px"><span style="font-size: 23px">{n}</span><span style="flex: 1; font-size: 18px; color: #6e3a1e">{l}</span><span style="font-size: 23px">{a} / {b}</span></div><div aria-hidden="true" style="height: 12px; background: #5a3220; padding: 2px"><div style="width: {min(p,100)}%; height: 100%; background: {c}; box-shadow: inset 0 2px 0 rgba(255,255,255,0.45)"></div></div><div style="display: flex; justify-content: space-between; font-size: 18px"><span>{p}%</span><span>{'Oogst! '+t if p>=100 else t}</span></div></div></li>'''
page('DorpUren.dc.html','16-bit dorp: Uren',CF,CC,CR,f'''
<div style="position: relative; height: 124px; flex-shrink: 0">{im('c-veld',390,124,'Akker met gewassen')}{chead('Urenregistratie',1)}</div>
<div style="flex: 1; padding: 0 10px; display: flex; flex-direction: column; justify-content: space-evenly">
<section class="pn" aria-label="Totale omzet" style="padding: 0 6px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px"><div>Omzet deze week<div style="font-size: 34px; line-height: 34px">€ 3.240</div></div><div>Deze maand<div style="font-size: 34px; line-height: 34px">€ 11.880</div></div></section>
<section class="pn" style="padding: 0 6px"><h2 style="{H2}">Opdrachtgevers</h2><ul style="{UL}">{cl}</ul></section>
<section class="pn" style="padding: 0 6px; display: flex; flex-direction: column; gap: 10px"><div style="display: flex; align-items: center; gap: 10px">{ic('uren',2,'#2f6f2a')}<span style="flex: 1; font-size: 22px">Klant A loopt sinds 09:15</span><button type="button" style="min-height: 44px; padding: 0 14px; background: #f0cf8c; box-shadow: inset 2px 2px 0 #fff3d6, 0 0 0 2px #3a1e14; font-size: 20px">Stop</button></div><button type="button" style="{CB}min-height: 52px; font-size: 24px">Uren schrijven</button></section></div>'''+cnav('uren'))

# ===== D NACHTSTAD =====
DF='family=Jersey+10&family=Jersey+15'; J="font-family: 'Jersey 10', sans-serif; "
DR="background: #120e2c; color: #ffffff; font-family: 'Jersey 15', sans-serif; font-size: 20px; line-height: 1.1;"
def dhead(): return f'''<header style="position: relative; height: 56px; padding: 0 6px 0 16px; display: flex; align-items: center; gap: 8px; flex-shrink: 0">{im('d-glove',40,40)}<span style="{J}font-size: 26px; flex: 1">Knockout</span><button type="button" aria-label="Menu openen" style="width: 48px; height: 48px; background: none; display: flex; align-items: center; justify-content: center">{ic('menu',2)}</button></header>'''
def dnav(a): return nav(a,'Nachtstad.dc.html','NachtstadUren.dc.html','position: relative; margin-top: auto; display: flex; background: #0b0820; padding: 6px 8px 12px; flex-shrink: 0; font-size: 17px',IT,'background: none; color: #ff8aa0; box-shadow: inset 0 4px 0 #ff3d68','background: none; color: #b8b0e6')
rows=''.join(f'''<li style="display: flex; align-items: center; gap: 14px; height: 40px"><span style="{J}font-size: 32px; width: 16px; color: #ffcf5e">{i+1}</span><span style="font-size: 22px">{t}</span></li>''' for i,t in enumerate(PR))
stars=''.join(f'''<li style="display: flex; align-items: center; gap: 12px; height: 42px; padding: 0 12px; background: #241a52">{ic('star',1,'#ffcf5e')}<span style="flex: 1; font-size: 21px">{t}</span><span style="font-size: 18px; color: #8fe8ee">{k}</span></li>''' for t,b,k in ST)
DB='background: #ff3d68; color: #120e2c; '
page('Nachtstad.dc.html','Nachtstad: Command Center',DF,'',DR,f'<div style="position: absolute; left: 0; top: -100px">{im("d-dak",390,600,"Bokser op een dak boven de stad bij zonsondergang")}</div>'+dhead()+f'''
<h1 style="position: relative; margin: 8px 16px 0; {J}font-size: 46px; line-height: 40px; font-weight: 400">Welkom terug,<br>Jaap</h1>
<div style="position: absolute; left: 0; right: 0; top: 398px; bottom: 74px; background: #120e2c; padding: 8px 16px 0; display: flex; flex-direction: column; gap: 8px">
<section><div style="display: flex; align-items: center; justify-content: space-between"><h2 style="margin: 0; {J}font-size: 28px; font-weight: 400; color: #ff8aa0">Top 3 prioriteiten</h2><button type="button" style="{DB}min-height: 44px; padding: 0 16px; font-size: 20px">Opslaan</button></div><ol style="{UL}">{rows}</ol></section>
<section><h2 style="margin: 0 0 6px; {J}font-size: 28px; font-weight: 400; color: #ff8aa0">Gesterde items</h2><ul style="{UL}gap: 4px">{stars}</ul></section></div>'''+dnav('home'))
lab=''
for (n,l,a,b,p,t),(x,w) in zip(CL,[(6,106),(126,106),(262,112)]):
    lab+=f'''<div style="position: absolute; left: {x}px; width: {w}px; top: 0; text-align: center"><div style="font-size: 21px">{n}</div><div style="{J}font-size: 32px; line-height: 30px; color: #ffcf5e">{a}/{b}</div><div style="font-size: 17px; color: #c9c2f0">{l}, {p}%</div></div>'''
page('NachtstadUren.dc.html','Nachtstad: Uren',DF,'',DR,f'<div style="position: absolute; left: 0; top: 0">{im("d-uren",390,380,"Drie flats: elk verlicht raam is een gewerkt uur")}</div>'+dhead()+f'''
<h1 style="position: absolute; left: 16px; top: 56px; margin: 0; {J}font-size: 40px; line-height: 40px; font-weight: 400">Urenregistratie</h1>
<div style="position: absolute; left: 0; right: 0; top: 388px; height: 76px">{lab}</div>
<div style="position: absolute; left: 16px; right: 16px; top: 482px; display: flex; flex-direction: column; gap: 14px">
<p style="margin: 0; display: flex; align-items: center; gap: 10px; font-size: 18px; color: #c9c2f0"><span aria-hidden="true" style="width: 12px; height: 14px; background: #ffcf5e"></span>Elk verlicht raam is een gewerkt uur</p>
<section aria-label="Totale omzet" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px"><div style="background: #241a52; padding: 12px"><span style="color: #c9c2f0">Omzet deze week</span><div style="{J}font-size: 38px; line-height: 36px">€ 3.240</div></div><div style="background: #241a52; padding: 12px"><span style="color: #c9c2f0">Deze maand</span><div style="{J}font-size: 38px; line-height: 36px">€ 11.880</div></div></section>
<section style="display: flex; align-items: center; gap: 10px"><span aria-hidden="true" style="width: 10px; height: 10px; background: #7fe0e6"></span><span style="flex: 1; font-size: 21px">Klant A loopt sinds 09:15</span><button type="button" style="min-height: 44px; padding: 0 18px; background: #3d2f80; font-size: 20px">Stop</button></section>
<button type="button" style="{DB}height: 54px; {J}font-size: 28px">Uren schrijven</button></div>'''+dnav('uren'))

import datetime
names=[('Main.dc.html','1A Command Center'),('ArcadeUren.dc.html','1B Uren'),('EenBit.dc.html','2A Command Center'),('EenBitUren.dc.html','2B Uren'),('Dorp.dc.html','3A Command Center'),('DorpUren.dc.html','3B Uren'),('Nachtstad.dc.html','4A Command Center'),('NachtstadUren.dc.html','4B Uren')]
B={};N={}
for i,(f_,t) in enumerate(names):
    B[f_]=dict(x=(i%2)*470,y=(i//2)*1290,w=390,h=844,title=t,is_interactive=True)
for i,t in enumerate(['1. Arcade','2. 1-bit desktop','3. 16-bit dorp','4. Nachtstad']):
    N[f's{i+1}']=dict(x=0,y=i*1290-230,text=t,kind='title1',maxW=860)
json.dump(dict(v=3,createdOnFiles=dict(v=1,at=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')),title='Knockout in pixel art: vier stijlen',launch=dict(view='canvas'),pages=[],boards=B,order=[n for n,_ in names],notes=N,designSystems=[]),open(f'{ROOT}/canvas.json','w'),ensure_ascii=False)
