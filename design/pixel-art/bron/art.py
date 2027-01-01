import numpy as np, math, os, random
from PIL import Image, ImageDraw
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32
def hx(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))
def render(parts,W,H,ramps,outline='#000000',dither=0.0,light=(-.5,-.65,.58),inner=True,amb=.12):
    """parts: (x0,y0,r0,x1,y1,r1,ramp[,group]) capsules, painter order"""
    L=np.array(light)/np.linalg.norm(light)
    img=np.zeros((H,W,4),np.uint8); idb=-np.ones((H,W),int); rb=np.empty((H,W),object)
    yy,xx=np.mgrid[0:H,0:W]+.5
    for i,p in enumerate(parts):
        x0,y0,r0,x1,y1,r1,rk=p[:7]; g=p[7] if len(p)>7 else i
        dx,dy=x1-x0,y1-y0; n=dx*dx+dy*dy
        t=np.clip(((xx-x0)*dx+(yy-y0)*dy)/n,0,1) if n else np.zeros_like(xx)
        r=r0+(r1-r0)*t; ex=xx-(x0+dx*t); ey=yy-(y0+dy*t); d=np.hypot(ex,ey); m=d<r
        z=np.sqrt(np.maximum(r*r-d*d,0)); s=(ex*L[0]+ey*L[1]+z*L[2])/r
        s=np.clip(amb+(1-amb)*np.clip(s,0,1),0,.999)
        ramp=ramps[rk]; k=len(ramp)
        th=(B4[(yy.astype(int)%4),(xx.astype(int)%4)]-.5)*dither
        q=np.clip(((s*k)+th).astype(int),0,k-1)
        for a in range(k):
            mm=m&(q==a); img[mm]=(*hx(ramp[a]),255)
        idb[m]=g; rb[m]=ramp[0]
    if outline:
        f=idb>=0; o=np.zeros_like(f)
        o[1:]|=f[:-1]; o[:-1]|=f[1:]; o[:,1:]|=f[:,:-1]; o[:,:-1]|=f[:,1:]
        o&=~f
        if inner:
            e=np.zeros_like(f); e[:,1:]|=(idb[:,1:]>idb[:,:-1])&f[:,:-1]; e[1:]|=(idb[1:]>idb[:-1])&f[:-1]
            e[:-1]|=(idb[:-1]>idb[1:])&f[1:]
            img[e]=(*hx(outline),255)
        img[o]=(*hx(outline),255)
    return Image.fromarray(img)
def glove(S,main,cuff,outline,dither=0):
    s=S/40
    P=[(9,31,7.5,14,26,7.5,'c',0),(16,24,10,20,17,11,'m',1),(20,17,11.5,27,15,10.5,'m',1),(24,22,8,29,19,7.5,'m',1),(18,25,5,25,24.5,5,'m',2)]
    P=[tuple(v*s if i<6 else v for i,v in enumerate(p)) for p in P]
    return render(P,S,S,{'m':main,'c':cuff},outline,dither)
def boxer(skin,trunk,glv,hair,shoe,outline,pose=0,s=1,dither=0):
    # faces right, 48x56
    q=pose
    P=[(20,34,4.2,15,43,3.5,'s'),(15,43,3.3,12,50,2.8,'s'),(11,52,2.6,15,53,2.4,'b'),
       (17,22,3.2,24,26,2.8,'s') ,
       (23,33,4.6,28,42,3.6,'s'),(28,42,3.4,28,50,2.8,'s'),(28,52,2.7,32,53,2.4,'b'),
       (21,20,6.6,21,28,5.6,'s',20),(20,30,6,22,34,6.4,'t',21),
       (24.5,10,5.8,25.5,12,5.4,'s',22),(21.5,9,4.6,22,6.8,4.4,'h',23),(22,5.6,3.4,27,5.2,2.6,'h',23)]
    if q==0: P+=[(24,26,2.8,31,20,2.8,'s',24),(33,17,4.4,34,16,4.2,'g',25),(18,20,3.2,24,26,3,'s',26),(24,26,2.8,28,21,2.6,'s',26),(29,18,4.2,30,17,4,'g',27)]
    else: P+=[(24,20,3,38,15,2.7,'s',24),(41,14,4.8,42,14,4.4,'g',25),(18,20,3.2,22,27,3,'s',26),(22,27,2.8,27,21,2.6,'s',26),(28,18,4.2,29,17,4,'g',27)]
    P=[tuple(v*s if i<6 else v for i,v in enumerate(p)) for p in P]
    im=render(P,int(48*s),int(57*s),dict(s=skin,t=trunk,g=glv,h=hair,b=shoe),outline,dither)
    d=ImageDraw.Draw(im); ex,ey=int(28*s),int(10.5*s); d.rectangle([ex,ey,ex,ey+max(1,int(s))],fill=outline)
    return im
def save(im,n,k):
    im.resize((im.width*k,im.height*k),0).save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'art',n+'.png'),optimize=True); print(n,im.size)
def comp(b,s,x,y): b.alpha_composite(s,(int(x),int(y))) if x>=0 and y>=0 else b.paste(s,(int(x),int(y)),s)
def flip(i): return i.transpose(Image.FLIP_LEFT_RIGHT)
R=random.Random(7)
def dith(im,box,stops):
    """vertical bayer gradient through colour stops"""
    x0,y0,x1,y1=box; n=len(stops)-1; px=im.load()
    for y in range(y0,y1):
        t=(y-y0)/(y1-y0)*n; i=min(int(t),n-1); f=t-i
        for x in range(x0,x1): px[x,y]=(*hx(stops[i+1] if f>B4[y%4][x%4] else stops[i]),255)

# ---------- A: arcade (3px, 130 wide) ----------
RED=['#8a0f1c','#d8232f','#ff6a5a']; YEL=['#b06a00','#ffc21a','#fff0a0']
def arcade():
    W,H=130,92; im=Image.new('RGBA',(W,H),'#0b0b1e'); d=ImageDraw.Draw(im)
    for r in range(6):
        for x in range(-3,W,7):
            xx=x+(r%2)*3; y=6+r*6; c=R.choice(['#2a2a6a','#23235a','#3a2a6a','#1d1d4a'])
            d.rectangle([xx+1,y,xx+3,y+2],fill=c); d.rectangle([xx,y+3,xx+4,y+6],fill=c)
    for _ in range(9): x,y=R.randrange(W),R.randrange(6,38); d.point([(x,y),(x+1,y),(x-1,y),(x,y-1),(x,y+1)],fill='#ffffff')
    d.rectangle([0,0,W,4],fill='#000000')
    for x in range(3,W,10): d.rectangle([x,1,x+4,3],fill='#ffe98a')
    d.rectangle([0,58,W,H],fill='#2c6fd6')
    for y in range(58,86):
        for x in range(W):
            if (x+y)%2==0 and y<62: im.putpixel((x,y),(*hx('#1b4aa8'),255))
    d.ellipse([22,66,108,84],fill='#4f93f2')
    for i,c in enumerate(['#ff3b3b','#ffffff','#3b7bff']):
        y=34+i*9; d.rectangle([0,y,W,y+1],fill=c)
    for x,c in ((6,'#ff3b3b'),(118,'#3b7bff')):
        d.rectangle([x,28,x+5,66],fill='#c9c9d9'); d.rectangle([x+4,28,x+5,66],fill='#7a7a92')
        for i in range(3): d.rectangle([x-1,32+i*9,x+6,37+i*9],fill=c)
    d.rectangle([0,86,W,H],fill='#8a0f1c'); d.rectangle([0,86,W,86],fill='#ff6a5a')
    a=boxer(['#a5552a','#e79a5b','#ffd09a'],['#1b4aa8','#3b7bff','#9cc4ff'],RED,['#1a0c08','#4a2412'],['#c9c9d9','#ffffff'],'#000000',1)
    b=flip(boxer(['#5a2f1c','#9a5a34','#c98a58'],['#0c6b3a','#22b45e','#8af0a8'],YEL,['#000000','#26262e'],['#26262e','#5a5a6a'],'#000000',0))
    d.ellipse([26,76,58,82],fill='#1b4aa8'); d.ellipse([70,76,102,82],fill='#1b4aa8')
    comp(im,a,20,24); comp(im,b,62,24)
    cx,cy=69,37
    for ang in range(0,360,45):
        for r in range(4,9 if ang%90 else 11): im.putpixel((int(cx+r*math.cos(math.radians(ang))),int(cy+r*math.sin(math.radians(ang)))),(*hx('#ffffff' if r<7 else '#ffc21a'),255))
    save(im,'a-ring',6)
    def head(skin,hair,sty,bg):
        h=Image.new('RGBA',(22,22),bg); P=[(11,24,8,11,26,8,'t',0),(11,11,6.5,11,13,6,'s',1)]
        P+= {'flat':[(8,5.5,3.2,14,5.5,3.2,'h',2)],'mohawk':[(11,2.5,2.2,11,6,2.2,'h',2)],'beard':[(7,6,2.6,15,6,2.6,'h',2),(8,17,2.8,14,17,2.8,'h',3)]}[sty]
        s=render(P,22,22,dict(s=skin,h=hair,t=RED),'#000000'); q=ImageDraw.Draw(s)
        for x in (8,13): q.rectangle([x,10,x+1,11],fill='#000000'); q.point((x,9),fill='#000000')
        q.point((x-3,9),fill='#000000') if 0 else None
        q.rectangle([9,15,12,15],fill='#000000'); h.alpha_composite(s); return h
    save(head(['#a5552a','#e79a5b','#ffd09a'],['#7a3a00','#d87a1a','#ffc21a'],'mohawk','#1b4aa8'),'a-k1',6)
    save(head(['#5a2f1c','#9a5a34','#c98a58'],['#000000','#26262e','#4a4a5a'],'beard','#0c6b3a'),'a-k2',6)
    save(head(['#b56a4a','#f0b088','#ffe0c4'],['#3a3a4a','#8a8a9a','#d9d9e6'],'flat','#6a1a7a'),'a-k3',6)
    save(glove(20,RED,['#9a9aae','#ffffff','#ffffff'],'#000000'),'a-glove',6)
# ---------- B: 1-bit (2px) ----------
def onebit():
    S=2.6
    G=[(9,31,7.5,14,26,7.5,'c',0),(16,24,10,20,17,11,'m',1),(20,17,11.5,27,15,10.5,'m',1),(24,22,8,29,19,7.5,'m',1),(18,25,5,25,24.5,5,'m',2)]
    g=render([tuple(v*S if i<6 else v for i,v in enumerate(p)) for p in G],104,104,{'m':['#000000','#000000','#ffffff'],'c':['#000000','#ffffff','#ffffff']},'#000000',2.1,light=(-.62,-.66,.42),amb=.1)
    q=ImageDraw.Draw(g)
    for k in range(3):
        a,b=(38+k*7,42-k*3); q.line([a,b,a+7,b+6],fill='white',width=3); q.line([a,b,a+7,b+6],fill='black')
    for o in (0,3): q.line([19+o,62+o*1.2,38+o,84+o*1.2-3],fill='black')
    # lacing + shadow
    W,H=171,100; im=Image.new('RGBA',(W,H),'#ffffff'); p=im.load()
    for y in range(H):
        for x in range(W):
            t=.10+.42*(y/H) if y<78 else .0
            if B4[y%4][x%4]<t and y<78: p[x,y]=(0,0,0,255)
    d=ImageDraw.Draw(im); d.line([0,78,W,78],fill='black')
    for y in range(79,H):
        for x in range(W):
            e=((x-82)/62)**2+((y-88)/8)**2
            if e<1 and B4[y%4][x%4]<(1-e)*1.3: p[x,y]=(0,0,0,255)
    comp(im,g,34,1)
    # motion bolts
    for (x,y,s) in ((18,16,1),(12,46,1),(146,20,-1),(150,54,-1)):
        pts=[(0,0),(8,3),(5,6),(13,10),(3,7),(6,4)]; q=[(x+s*a,y+b) for a,b in pts]
        d.polygon(q,fill='white',outline='black')
    save(im,'b-glove',4)
    save(render([(9,9,7.5,9,9,7.5,'m')],18,18,{'m':['#000000','#ffffff']},'#000000',1),'b-ball',4)
    # stopwatch 
    S=64; w=render([(32,9,4,32,9,4,'m',0),(32,36,25,32,36,25,'m',1)],S,S,{'m':['#000000','#ffffff']},'#000000',1.0); q=ImageDraw.Draw(w)
    q.rectangle([30,8,34,13],fill='black'); q.ellipse([13,17,51,55],fill='white',outline='black',width=1)
    for a in range(0,360,30):
        r1=15 if a%90 else 13
        q.line([32+r1*math.cos(math.radians(a)),36+r1*math.sin(math.radians(a)),32+17*math.cos(math.radians(a)),36+17*math.sin(math.radians(a))],fill='black')
    q.line([32,36,32,23],fill='black',width=2); q.line([32,36,41,41],fill='black',width=2); q.rectangle([31,35,33,37],fill='black')
    save(w,'b-watch',4)
    for n,t in (('b-d25',.25),('b-d50',.5),('b-d12',.125)):
        z=Image.new('RGBA',(8,8),'white')
        for y in range(8):
            for x in range(8):
                if B4[y%4][x%4]<t: z.putpixel((x,y),(0,0,0,255))
        save(z,n,2)
# ---------- C: 16-bit dorp (2px, 195 wide) ----------
def village():
    W,H=195,128; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
    dith(im,(0,0,W,80),['#5bb8e8','#8fd6f0','#d8f3ee'])
    for cx,cy,s in ((34,20,1),(118,13,1.2),(172,30,.8)):
        c=render([(cx-10*s,cy+3,5*s,cx+12*s,cy+3,4.5*s,'c',0),(cx-3*s,cy-1,7*s,cx,cy,7*s,'c',0),(cx+6*s,cy,5.5*s,cx+6*s,cy+1,5*s,'c',0)],W,H,{'c':['#a9d5ea','#e4f6fa','#ffffff']},None); im.alpha_composite(c)
    for x in range(W):
        y=int(58+7*math.sin(x/23)+3*math.sin(x/9)); d.line([x,y,x,H],fill='#7fbf8a'); d.point((x,y),fill='#a8dca0')
        y=int(68+5*math.sin(x/17+2)); d.line([x,y,x,H],fill='#57a560'); d.point((x,y),fill='#86cc72')
    d.rectangle([0,80,W,H],fill='#6cbf4b')
    for _ in range(240):
        x,y=R.randrange(W),R.randrange(82,H); c=R.choice(['#58a83e','#86d45e','#58a83e']); d.line([x,y,x,y+1],fill=c)
    # path
    for y in range(92,H):
        cx=66+ (y-92)*.55; w=7+(y-92)*.33
        for x in range(int(cx-w),int(cx+w)):
            e=min(x-(cx-w),cx+w-x); im.putpixel((x,y),(*hx('#c9954f' if e<2 else R.choice(['#e8bf77','#e8bf77','#e8bf77','#dcae64'])),255))
    d.rectangle([90,30,97,50],fill='#4a2a1c'); d.rectangle([91,31,96,50],fill='#a8968c'); d.line([91,31,96,31],fill='#d8ccc4')
    # hut
    d.rectangle([30,56,102,93],fill='#4a2a1c'); 
    for y in range(57,92,5): d.rectangle([31,y,101,y+3],fill='#b9743c'); d.line([31,y,101,y],fill='#dc9a58')
    for i in range(25):
        y=30+i; x0,x1=46-i,86+i; d.line([x0-4,y,x1+4,y],fill='#4a1a22'); d.line([x0-3,y,x1+3,y],fill=['#d6453f','#d6453f','#b23238','#8e2430'][i%4])
        for x in range(x0-3+(i//4%2)*3,x1+3,6): d.point((x,y),fill='#8e2430')
    d.rectangle([22,55,110,56],fill='#4a1a22')
    d.rectangle([58,68,74,93],fill='#4a2a1c'); d.rectangle([59,69,73,93],fill='#7a4524'); d.rectangle([60,70,65,92],fill='#8f5530'); d.rectangle([71,81,72,82],fill='#ffd75a')
    for x in (37,83):
        d.rectangle([x,67,x+13,79],fill='#4a2a1c'); d.rectangle([x+1,68,x+12,78],fill='#ffe08a'); d.rectangle([x+1,68,x+5,72],fill='#fff6cf'); d.line([x+6,68,x+6,78],fill='#4a2a1c'); d.line([x+1,73,x+12,73],fill='#4a2a1c')
        d.rectangle([x-1,80,x+14,82],fill='#7a4524')
        for k in range(x,x+14,3): d.rectangle([k,79,k+1,80],fill=R.choice(['#ff7a9a','#fff0a0','#ffffff']))
    s=glove(20,['#7a1526','#c42a34','#ee5a4e','#ff9a84'],['#c9b088','#fff3d6','#ffffff'],'#3a1420'); d.rectangle([54,37,78,57],fill='#4a2a1c'); d.rectangle([55,38,77,56],fill='#f0d29a'); comp(im,s,57,37)
    pass
    for i,(x,y,r) in enumerate(((95,29,3),(99,22,4),(104,14,5))): im.alpha_composite(render([(x,y,r,x,y,r,'c')],W,H,{'c':['#d9e4e8','#f4fafa']},None))
    # tree with punching bag
    G=['#1f5a3a','#2f8045','#55ab4c','#93d765']
    t=render([(168,96,5,167,66,4,'t',0),(166,70,3,148,58,2.4,'t',0),(150,46,11,152,50,11,'g',1),(172,36,15,170,42,15,'g',1),(186,54,10,184,56,10,'g',1),(164,54,9,166,56,9,'g',1)],W,H,{'t':['#4a2a1c','#7a4524','#a5683a'],'g':G},'#1a3a2c',1.1,inner=False); im.alpha_composite(t)
    d=ImageDraw.Draw(im)
    d.line([146,60,146,70],fill='#3a2a2a'); im.alpha_composite(render([(146,75,5.5,146,88,5.5,'r')],W,H,{'r':['#7a1526','#c42a34','#ee5a4e']},'#3a1420')); ImageDraw.Draw(im).rectangle([141,79,151,81],fill='#fff3d6')
    # fence
    for x in range(2,28,8): d.rectangle([x,84,x+3,96],fill='#4a2a1c'); d.rectangle([x+1,85,x+2,95],fill='#dc9a58')
    d.rectangle([0,88,29,90],fill='#b9743c'); d.line([0,91,29,91],fill='#4a2a1c')
    # hero chibi facing right
    K=[(16,34,2.8,15,38,2.8,'b',0),(22,34,2.8,23,38,2.8,'b',0),(19,27,5.4,19,31,5.4,'j',1),(19,14,9.5,19,16,9.2,'s',2),(17,9.5,9,20,8.5,8.6,'h',3),(11,14,3,11,17,2.6,'h',3),(27,28,4.2,28,27.5,4,'g',5),(12,28,4,12,29,4,'g',4)]
    k=render(K,40,44,dict(b=['#2a2a4a','#46507e'],j=['#1b5a7a','#2f8fae','#7ad0d8'],s=['#c97a4e','#f2b583','#ffdcb0'],h=['#3a1e14','#6e3a1e','#a3602c'],g=['#7a1526','#c42a34','#ee5a4e']),'#2a1420')
    q=ImageDraw.Draw(k); q.rectangle([20,16,21,19],fill='#2a1420'); q.rectangle([25,16,26,19],fill='#2a1420'); q.point([(20,16),(25,16)],fill='#ffffff'); q.point([(18,21),(27,21)],fill='#f08a7a')
    d=ImageDraw.Draw(im); d.ellipse([104,113,130,120],fill='#4d9638'); comp(im,k,98,76)
    for x,y in ((14,108),(34,118),(178,112),(150,118),(186,100),(48,104)):
        c=R.choice(['#ff7a9a','#fff0a0','#ffffff']); d.point([(x-1,y),(x+1,y),(x,y-1),(x,y+1)],fill=c); d.point((x,y),fill='#ffb300'); d.line([x,y+2,x,y+3],fill='#2f8045')
    save(im,'c-dorp',4)
    # field strip
    W,H=195,62; f=Image.new('RGBA',(W,H)); dith(f,(0,0,W,30),['#f7b267','#fbd58a','#fff0c0']); d=ImageDraw.Draw(f)
    d.ellipse([150,6,170,26],fill='#fff8dc')
    for x in range(W):
        y=int(24+4*math.sin(x/21+1)); d.line([x,y,x,H],fill='#8aa85a'); y=int(29+3*math.sin(x/13)); d.line([x,y,x,H],fill='#6c9a44')
    d.rectangle([0,34,W,H],fill='#7a4a2c')
    for y in range(34,H,7): d.rectangle([0,y,W,y+1],fill='#5a3220'); d.line([0,y+3,W,y+3],fill='#94603a')
    for r in range(4):
        for i,x in enumerate(range(6,W,13)):
            crop(d,x+(r%2)*3,38+r*7,[3,2,3,1][r] if i%5 else 2,.0)
    save(f,'c-veld',4)
    for st in (1,2,3):
        z=Image.new('RGBA',(24,24),(0,0,0,0)); q=ImageDraw.Draw(z); q.ellipse([2,17,21,23],fill='#5a3220'); q.ellipse([3,17,20,21],fill='#94603a')
        if st==1: im2=render([(12,19,1.2,12,13,1,'g',0),(11,13,1,7,10,2,'g',0),(13,13,1,17,10,2,'g',0)],24,24,{'g':G[1:]},'#1a3a2c',0)
        elif st==2: im2=render([(12,19,1.2,12,8,1,'g',0),(11,15,1,5,11,2.4,'g',0),(13,14,1,19,10,2.4,'g',0),(12,8,1.5,12,5,2.8,'g',0)],24,24,{'g':G[1:]},'#1a3a2c',0)
        else: im2=render([(11,10,1,5,6,2.6,'g',0),(13,10,1,19,6,2.6,'g',0),(12,9,1,12,4,2.4,'g',0),(12,15,6,12,16,6,'p',1)],24,24,{'g':G[1:],'p':['#b04a10','#f08a24','#ffc65a']},'#3a1420',0)
        z.alpha_composite(im2); save(z,f'c-plant{st}',4)
    # panel frame 24x24, slice 8
    p=Image.new('RGBA',(24,24),(0,0,0,0)); q=ImageDraw.Draw(p)
    q.rectangle([1,0,22,23],fill='#3a1e14'); q.rectangle([0,1,23,22],fill='#3a1e14'); q.rectangle([1,1,22,22],fill='#b9743c'); q.line([1,1,22,1],fill='#f0b878'); q.line([1,1,1,22],fill='#dc9a58'); q.line([1,22,22,22],fill='#7a4524'); q.line([22,2,22,22],fill='#7a4524')
    q.rectangle([4,4,19,19],fill='#5a3220'); q.rectangle([5,5,18,18],fill='#fbe9c0'); q.line([5,5,18,5],fill='#dcbf88')
    for x,y in ((2,2),(20,2),(2,20),(20,20)): q.rectangle([x,y,x+1,y+1],fill='#ffd75a')
    save(p,'c-frame',2)
def crop(d,x,y,st,_):
    if st==1: d.line([x,y,x,y+2],fill='#93d765')
    elif st==2: d.line([x,y-2,x,y+2],fill='#55ab4c'); d.point([(x-1,y-1),(x+1,y-2),(x-2,y-2),(x+2,y-3)],fill='#93d765')
    else:
        d.point([(x-1,y-2),(x+1,y-2),(x,y-3)],fill='#93d765'); d.rectangle([x-2,y-1,x+2,y+2],fill='#f08a24'); d.point([(x-1,y-1),(x-1,y)],fill='#ffc65a'); d.line([x+2,y,x+2,y+2],fill='#b04a10')
# ---------- D: nachtstad (2px, 195x422) ----------
def bld(d,im,x,w,top,bot,body,edge,lit,rnd=None,density=.3,win=None):
    d.rectangle([x,top,x+w-1,bot],fill=body); d.line([x,top,x,bot],fill=edge); d.line([x,top,x+w-1,top],fill=edge)
    for yy in range(top+5,bot-3,6):
        for xx in range(x+3,x+w-3,5):
            if R.random()<density: d.rectangle([xx,yy,xx+1,yy+2],fill=R.choice(lit))
def sky(im,h,stops): dith(im,(0,0,im.width,h),stops)
def night():
    W,H=195,300; im=Image.new('RGBA',(W,H)); sky(im,215,['#0d1033','#1b1a52','#3d2670','#7c3486','#c94f7c','#f58a6b','#ffcf87']); d=ImageDraw.Draw(im)
    for _ in range(70):
        x,y=R.randrange(W),R.randrange(100); d.point((x,y),fill=R.choice(['#ffffff','#a9b4ff','#6a6ac0']))
    d.ellipse([128,96,170,138],fill='#ffe9b8'); 
    for y in range(118,139,5): 
        for x in range(126,172):
            if (x-149)**2+(y-117)**2<=21.5**2: im.putpixel((x,y),(*hx('#e0688a'),255)); 
    x=0
    while x<W: w=R.randrange(10,20); t=R.randrange(134,168); d.rectangle([x,t,x+w,H],fill='#8a3f86'); (d.line([x+w//2,t-9,x+w//2,t],fill='#8a3f86') if R.random()<.4 else 0); x+=w
    x=-4
    while x<W: w=R.randrange(16,28); t=R.randrange(156,196); bld(d,im,x,w,t,H,'#4a2a74','#7a3f94',['#ffb867','#ffd98a','#e0688a'],density=.28); x+=w+R.randrange(0,3)
    x=-8
    for w,t in ((34,190),(26,214),(38,176),(30,206),(24,222),(36,186),(30,212)):
        bld(d,im,x,w,t,H,'#241a52','#5a3a8a',['#ffd36e','#ffb14a','#7fe0e6'],density=.34); x+=w-1
    # watertoren
    d.rectangle([84,158,98,170],fill='#1a1440'); d.polygon([(82,158),(91,150),(100,158)],fill='#1a1440'); d.line([85,170,83,176],fill='#1a1440'); d.line([97,170,99,176],fill='#1a1440'); d.line([84,160,84,169],fill='#7a3f94')
    # neon handschoen op dak
    n=glove(30,['#ff3d68','#ff3d68','#ff7a92'],['#7fe0e6','#c8fbff'],'#14102e'); 
    d.rectangle([146,152,186,185],fill='#14102e'); d.rectangle([147,153,185,184],outline='#ff3d68'); comp(im,n,151,153); d.line([152,185,152,187],fill='#14102e'); d.line([180,185,180,187],fill='#14102e')
    # dak voorgrond
    Y=246; d.rectangle([0,Y,W,H],fill='#120e2c'); d.rectangle([0,Y,W,Y+3],fill='#3a2a6a'); d.line([0,Y,W,Y],fill='#e0688a')
    for y in range(Y+8,H,6):
        for x in range((y//6%2)*6,W,12): d.line([x,y,x+9,y],fill='#1c1640')
    # bokser op dak, tegenlicht
    b=boxer(['#2a1a4e','#5a2f6e','#f58a6b'],['#241a52','#7c3486','#ffcf87'],['#7a1540','#ff3d68','#ffb0a0'],['#120e2c','#2a1a4e'],['#120e2c','#e0688a'],'#120e2c',1); comp(im,b,30,190)
    d.rectangle([4,226,20,246],fill='#120e2c'); d.line([4,226,20,226],fill='#e0688a'); 
    for y in range(230,244,3): d.line([6,y,18,y],fill='#3a2a6a')
    # kat
    cat=["..#...#....","..##.##....","..#####....","..#o#o#....","..#####....","...####....","..#######..","..########.","..########.","..########.",".#########.","#..#######."]
    for j,r in enumerate(cat):
        for i,c in enumerate(r):
            if c!='.': im.putpixel((108+i,Y-12+j),(*hx('#ffd36e' if c=='o' else '#0b0820'),255))
    for (i,j) in ((2,0),(6,0),(3,1),(5,1),(8,6),(9,7)): im.putpixel((108+i,Y-13+j),(*hx('#ff8aa0'),255))
    save(im,'d-dak',4)
    # uren skyline: 1 raam = 1 uur (A 24/32, B 42/40, C 18/60)
    W,H=195,190; im=Image.new('RGBA',(W,H)); sky(im,190,['#0d1033','#1b1a52','#3d2670','#7c3486','#c94f7c','#f58a6b']); d=ImageDraw.Draw(im)
    for _ in range(50): d.point((R.randrange(W),R.randrange(70)),fill=R.choice(['#ffffff','#a9b4ff','#6a6ac0']))
    x=0
    while x<W: w=R.randrange(9,17); t=R.randrange(108,140); d.rectangle([x,t,x+w,H],fill='#5a2f7c'); x+=w
    G=180
    for x,cols,rows,n,extra in ((10,4,8,24,0),(66,5,8,40,2),(130,6,10,18,0)):
        cw,ch=8,11; w=cols*cw+7; h=rows*ch+8; top=G-h
        d.rectangle([x,top,x+w-1,G],fill='#1b1546'); d.rectangle([x,top,x+w-1,top+2],fill='#3a2a6a'); d.line([x,top,x,G],fill='#e0688a'); d.line([x-1,top,x+w,top],fill='#e0688a')
        k=0
        for r in range(rows):
            for c in range(cols):
                xx=x+4+c*cw; yy=G-10-r*ch; on=k<n; k+=1
                d.rectangle([xx,yy,xx+5,yy+6],fill='#ffcf5e' if on else '#2f2768')
                if on: d.rectangle([xx,yy,xx+5,yy+1],fill='#fff3b8'); d.line([xx,yy+6,xx+5,yy+6],fill='#ff9d3c')
        if extra:
            d.line([x+w//2,top-20,x+w//2,top],fill='#e0688a'); 
            for c in range(extra): xx=x+w//2-9+c*11; d.rectangle([xx-1,top-9,xx+7,top-1],fill='#1b1546'); d.rectangle([xx,top-8,xx+6,top-2],fill='#7fe0e6')
        else: d.rectangle([x+5,top-7,x+12,top-1],fill='#1b1546'); d.line([x+w-8,top-12,x+w-8,top],fill='#1b1546')
    d.rectangle([0,G,W,H],fill='#120e2c'); d.line([0,G,W,G],fill='#e0688a')
    for x in range(4,W,16): d.rectangle([x,G+5,x+7,G+5],fill='#ffcf5e')
    save(im,'d-uren',4)
    save(glove(20,['#a01848','#ff3d68','#ff9aa8'],['#3aa0b8','#7fe0e6','#d8fdff'],'#120e2c'),'d-glove',4)
arcade(); onebit(); village(); night()
