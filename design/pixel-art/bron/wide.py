import os,re,math,random
HIER=os.path.dirname(os.path.abspath(__file__))
src=open(HIER+'/art.py').read().rsplit('arcade(); onebit()',1)[0]
exec(src)
OUT=os.path.normpath(HIER+'/../../../public/pixel')+'/'
import os; os.makedirs(OUT,exist_ok=True)
def out(im,n,k=2):
    im=im.resize((im.width*k,im.height*k),0)
    if n.startswith(('dorp','veld')): im=im.convert('RGB').quantize(128,dither=0)
    im.save(OUT+n+'.png',optimize=True); print(n,im.size,os.path.getsize(OUT+n+'.png'))
G=['#1f5a3a','#2f8045','#55ab4c','#93d765']
# bestaande scene (195 breed) als middenstuk
_save=save; cap={}
def save(im,n,k): cap[n]=im.copy()
village()
W,H=960,128; OX=(W-195)//2
def scene():
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); R2=random.Random(3)
    dith(im,(0,0,W,80),['#5bb8e8','#8fd6f0','#d8f3ee'])
    for cx in range(40,W,120):
        if OX-30<cx<OX+215: continue
        cy=R2.randrange(12,34); s=R2.uniform(.8,1.3)
        im.alpha_composite(render([(cx-10*s,cy+3,5*s,cx+12*s,cy+3,4.5*s,'c',0),(cx-3*s,cy-1,7*s,cx,cy,7*s,'c',0),(cx+6*s,cy,5.5*s,cx+6*s,cy+1,5*s,'c',0)],W,H,{'c':['#a9d5ea','#e4f6fa','#ffffff']},None))
    d=ImageDraw.Draw(im)
    for x in range(W):
        u=x-OX
        y=int(58+7*math.sin(u/23)+3*math.sin(u/9)); d.line([x,y,x,H],fill='#7fbf8a'); d.point((x,y),fill='#a8dca0')
        y=int(68+5*math.sin(u/17+2)); d.line([x,y,x,H],fill='#57a560'); d.point((x,y),fill='#86cc72')
    d.rectangle([0,80,W,H],fill='#6cbf4b')
    for _ in range(1200):
        x,y=R2.randrange(W),R2.randrange(82,H); d.line([x,y,x,y+1],fill=R2.choice(['#58a83e','#86d45e','#58a83e']))
    # hek, bomen, struiken links en rechts
    for x in list(range(OX-250,OX,8))+list(range(OX+215,OX+430,8)):
        d.rectangle([x,84,x+3,96],fill='#4a2a1c'); d.rectangle([x+1,85,x+2,95],fill='#dc9a58')
    for a,b in ((OX-250,OX),(OX+215,OX+426)): d.rectangle([a-2,88,b,90],fill='#b9743c'); d.line([a-2,91,b,91],fill='#4a2a1c')
    def tree(x,y,s):
        P=[(x,y,5*s,x,y-28*s,4*s,'t',0),(x-13*s,y-40*s,10*s,x-12*s,y-37*s,10*s,'g',1),(x+13*s,y-39*s,10*s,x+12*s,y-36*s,10*s,'g',1),(x,y-52*s,14*s,x-1,y-47*s,14*s,'g',1),(x,y-33*s,9*s,x+1,y-32*s,9*s,'g',1)]
        im.alpha_composite(render(P,W,H,{'t':['#4a2a1c','#7a4524','#a5683a'],'g':G},'#1a3a2c',1.1,inner=False))
    for x,y,s in ((40,92,.8),(95,98,1.05),(170,90,.7),(230,96,.95),(300,92,.75),(350,100,1.1),(640,94,.85),(700,99,1.05),(760,90,.7),(840,97,1),(905,92,.8)): tree(x,y,s)
    for x,y in ((60,112),(205,116),(268,108),(330,120),(620,116),(735,112),(800,118),(880,110)):
        im.alpha_composite(render([(x-5,y,5,x+5,y,5,'g',0),(x,y-3,5,x,y-3,5,'g',0)],W,H,{'g':G},'#1a3a2c',1,inner=False))
    d=ImageDraw.Draw(im)
    for _ in range(60):
        x,y=R2.randrange(W),R2.randrange(100,H-4); c=R2.choice(['#ff7a9a','#fff0a0','#ffffff']); d.point([(x-1,y),(x+1,y),(x,y-1),(x,y+1)],fill=c); d.point((x,y),fill='#ffb300'); d.line([x,y+2,x,y+3],fill='#2f8045')
    return im
wide=scene(); wide.paste(cap['c-dorp'],(OX,0))
# naad: boomkroon rechts loopt door de rand van het middenstuk
wide.alpha_composite(render([(OX+186,54,10,OX+184,56,10,'g',1),(OX+172,36,15,OX+170,42,15,'g',1),(OX+164,54,9,OX+166,56,9,'g',1)],W,H,{'g':G},'#1a3a2c',1.1,inner=False).crop((OX+190,0,W,H)),(OX+190,0))
def night(im,horizon,moon):
    a=np.asarray(im.convert('RGB')).astype(float); r,g,b=a[...,0],a[...,1],a[...,2]
    warm=(r>235)&(g>200)&(b<215)&(r-b>30)            # ramen, bloemen, zon
    l=(.3*r+.59*g+.11*b)/255; o=np.stack([r*.36+l*16,g*.40+l*20,b*.40+l*50+18],-1)
    im2=Image.fromarray(np.clip(o,0,255).astype(np.uint8)).convert('RGBA'); p=im2.load(); s=im.convert('RGB').load(); rr=random.Random(5)
    sky={hx(c) for c in ('#5bb8e8','#8fd6f0','#d8f3ee','#f7b267','#fbd58a','#fff0c0')}
    stops=[hx(c) for c in ('#0f1838','#1c2a5a','#33407a')]
    for y in range(horizon):
        for x in range(im.width):
            if s[x,y] in sky:
                t=y/horizon*2; i=min(int(t),1); p[x,y]=(*(stops[i+1] if t-i>B4[y%4][x%4] else stops[i]),255)
                if rr.random()<.004 and y<horizon*.7: p[x,y]=(230,235,255,255)
    for y,x in zip(*np.where(warm)):
        if s[int(x),int(y)] not in sky: p[int(x),int(y)]=(*s[int(x),int(y)],255) if s[int(x),int(y)] in {hx('#ffe08a'),hx('#fff6cf'),hx('#ffd75a')} else p[int(x),int(y)]
    if moon:
        d=ImageDraw.Draw(im2); x,y=moon; d.ellipse([x-9,y-9,x+9,y+9],fill='#fff3cf'); d.ellipse([x-5,y-4,x-2,y-1],fill='#e3d3a4'); d.ellipse([x+2,y+2,x+5,y+5],fill='#e3d3a4')
    return im2
out(wide,'dorp-dag'); out(night(wide,82,(OX+146,13)),'dorp-nacht')
W,H=960,62; f=Image.new('RGBA',(W,H)); dith(f,(0,0,W,30),['#f7b267','#fbd58a','#fff0c0']); d=ImageDraw.Draw(f); SX=W//2+62; d.ellipse([SX-10,6,SX+10,26],fill='#fff8dc')
for x in range(W):
    y=int(24+4*math.sin(x/21+1)); d.line([x,y,x,H],fill='#8aa85a'); y=int(29+3*math.sin(x/13)); d.line([x,y,x,H],fill='#6c9a44')
d.rectangle([0,34,W,H],fill='#7a4a2c')
for y in range(34,H,7): d.rectangle([0,y,W,y+1],fill='#5a3220'); d.line([0,y+3,W,y+3],fill='#94603a')
for r in range(4):
    for i,x in enumerate(range(6,W,13)): crop(d,x+(r%2)*3,38+r*7,[3,2,3,1][r] if i%5 else 2,0)
out(f,'veld-dag')
f2=f.copy(); ImageDraw.Draw(f2).ellipse([SX-10,6,SX+10,26],fill='#fbd58a'); out(night(f2,30,(SX,13)),'veld-nacht')
for i in (1,2,3): out(cap[f'c-plant{i}'],f'plant-{i}')
def frame(paper,line,wood,hi,mid,lo,gold):
    p=Image.new('RGBA',(24,24),(0,0,0,0)); q=ImageDraw.Draw(p)
    q.rectangle([1,0,22,23],fill=line); q.rectangle([0,1,23,22],fill=line); q.rectangle([1,1,22,22],fill=wood); q.line([1,1,22,1],fill=hi); q.line([1,1,1,22],fill=mid); q.line([1,22,22,22],fill=lo); q.line([22,2,22,22],fill=lo)
    q.rectangle([4,4,19,19],fill=lo); q.rectangle([5,5,18,18],fill=(0,0,0,0))
    for x,y in ((2,2),(20,2),(2,20),(20,20)): q.rectangle([x,y,x+1,y+1],fill=gold)
    return p
out(frame(0,'#3a1e14','#b9743c','#f0b878','#dc9a58','#7a4524','#ffd75a'),'kader-dag')
out(frame(0,'#150c08','#6b4326','#a06c42','#86562f','#41270f','#e0b23c'),'kader-nacht')
R3=random.Random(9)
for n,b,c in (('gras-dag','#a5d673',['#96ca64','#b6e287']),('gras-nacht','#1c3a34',['#23463d','#17322d'])):
    t=Image.new('RGBA',(48,48),b); q=ImageDraw.Draw(t)
    for _ in range(26): x,y=R3.randrange(2,46),R3.randrange(2,45); k=R3.choice(c); q.line([x,y,x,y+1],fill=k); q.point((x+1,y+1),fill=k)
    out(t,n)
out(glove(20,['#7a1526','#c42a34','#ee5a4e','#ff9a84'],['#c9b088','#fff3d6','#ffffff'],'#3a1420'),'handschoen',4)
