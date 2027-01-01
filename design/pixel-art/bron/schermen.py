"""Illustraties per scherm, 960x100 (x2): borden, crud, km, content, instellingen; dag en nacht.
Mobiel toont x 382-578; het titelbord dekt daar y<30 af."""
import os,sys
HIER=os.path.dirname(os.path.abspath(__file__))
exec(open(HIER+'/ring.py').read().split('day,_=scene(')[0].split('def scene(sun)')[0])
H=100
def out(im,n,k=2):
    im=im.resize((im.width*k,im.height*k),0).convert('RGB').quantize(160,dither=0); im.save(OUT+n+'.png',optimize=True); print(n,im.size,os.path.getsize(OUT+n+'.png'))
SKY={'blauw':['#5bb8e8','#8fd6f0','#d8f3ee'],'ochtend':['#8fb8e8','#f0c0c8','#ffe6c8']}
def night(im,horizon,lamps,moon=None,stars=True):
    """lamps: (x,y,straal,kracht); binnen de straal blijft de dagkleur, met een gerasterde rand"""
    s=np.asarray(im.convert('RGB')); a=s.astype(float); r,g,b=a[...,0],a[...,1],a[...,2]; l=(.3*r+.59*g+.11*b)/255
    o=np.stack([r*.36+l*16,g*.40+l*20,b*.40+l*50+18],-1)
    yy,xx=np.mgrid[0:im.height,0:im.width]; th=np.array(B4)[yy%4,xx%4]
    sky=np.zeros(r.shape,bool)
    for c in {c for v in SKY.values() for c in v}: sky|=(s==np.array(hx(c))).all(-1)
    sky&=yy<horizon
    for x,y,rad,k in lamps:
        q=np.clip((1.25-np.hypot((xx-x),(yy-y)*1.25)/rad)*2.2,0,1)
        q=np.floor(q*3+th)/3; q=np.clip(q,0,1)*k; q[sky]=0; q[:30 if stars and moon else 0]=0
        o=np.maximum(o,(a*np.array([.95,.87,.78]))*q[...,None]+o*(1-q[...,None]))
    stops=[hx(c) for c in ('#0f1838','#1c2a5a','#33407a')]; t=yy/horizon*2; i=np.minimum(t.astype(int),1); pick=np.clip(i+((t-i)>th),0,2)
    o[sky]=np.array(stops)[pick][sky]; rr=np.random.RandomState(5)
    if stars: o[sky&(rr.rand(*sky.shape)<.005)&(yy<horizon*.7)]=(230,235,255)
    lampc=(s==np.array(hx('#ffe08a'))).all(-1)|(s==np.array(hx('#fff6cf'))).all(-1); o[lampc]=a[lampc]
    m=Image.fromarray(np.clip(o,0,255).astype(np.uint8)).convert('RGBA')
    if moon:
        d=ImageDraw.Draw(m); x,y=moon; d.ellipse([x-8,y-8,x+8,y+8],fill='#fff3cf'); d.ellipse([x-4,y-4,x-2,y-1],fill='#e3d3a4'); d.ellipse([x+2,y+1,x+5,y+4],fill='#e3d3a4')
    return m
_dith=dith
def dith(im,box,stops): _dith(im,(max(0,box[0]),box[1],min(im.width,box[2]),box[3]),stops)
def R_(im,*P,ramps,ol=OL,inner=False): im.alpha_composite(render(list(P),im.width,im.height,ramps,ol,inner=inner))
def rect(d,x0,y0,x1,y1,f,ol='#4a2a1c'): d.rectangle([x0,y0,x1,y1],fill=f,outline=ol)
def man(im,x,y,skin,hair,top,glv=None,legs=None,arms='rust',run=False,cap=None,apron=None,hood=None,face=1,sit=False):
    """poppetje van 44x46, voeten op y"""
    S=skin; g=glv or skin
    if run: L=[(17,33,3,10,35,2.6,'l',0),(10,35,2.4,7,38,2.6,'b',0),(22,33,3,27,37,2.8,'l',0),(27,38,2.6,30,40,2.4,'b',0)]
    elif sit: L=[(17,33,3,27,34,2.8,'l',0),(27,34,2.8,28,40,2.6,'b',0)]
    else: L=[(16,33,2.8,15,38,2.8,'l',0),(15,40,2.4,16,40,2.4,'b',0),(22,33,2.8,23,38,2.8,'l',0),(23,40,2.4,24,40,2.4,'b',0)]
    P=L+[(19,26,5.6,19,31,5.6,'t',1),(19,14,9.5,19,16,9.2,'s',2)]
    if hood: P+=[(17,12,10,18,10,9.4,'t',3),(22,16,6.4,22,17,6.2,'s',4)]
    else: P+=[(17,9.5,9,20,8.5,8.6,'h',3),(11,14,3,11,17,2.6,'h',3)]
    A={'rust':[(26,26,2.6,28,30,2.4,'t',5),(28.5,31,3,28.5,31.5,3,'g',6),(12,26,2.6,10.5,30,2.4,'t',5),(10.5,31.5,3,10.5,32,3,'g',6)],
       'wijs':[(25,25,2.6,33,20,2.3,'t',5),(35,19,2.8,35.5,19,2.8,'g',6),(12,26,2.6,11,30,2.4,'t',5),(11,31.5,2.8,11,32,2.8,'g',6)],
       'ren':[(25,26,2.8,31,28,2.5,'t',5),(33,25,3.8,33.5,24.5,3.8,'g',6),(13,26,2.8,8,29,2.5,'t',5),(6.5,31,3.8,6.5,31.5,3.8,'g',6)],
       'hoog':[(25,24,2.6,31,16,2.4,'t',5),(33,12,4.2,33,11,4.2,'g',6),(13,26,2.6,11,30,2.4,'t',5),(11,32,3.8,11,32.5,3.8,'g',6)],
       'werk':[(25,26,2.7,31,29,2.4,'t',5),(33,29.5,2.8,34,29.5,2.8,'g',6),(20,27,2.7,27,31,2.4,'t',5),(29,31,2.8,29.5,31,2.8,'g',6)],
       'foto':[(25,26,2.6,29,20,2.3,'t',5),(29,18.5,2.6,29,18,2.6,'g',6)]}[arms]
    P+=A
    k=render(P,46,46,dict(l=legs or ['#2a2a4a','#46507e','#6a76a8'],b=['#1e1a26','#3a3444','#5a5266'],t=top,s=S,h=hair,g=g),OL)
    q=ImageDraw.Draw(k)
    for ex in (20,25): q.rectangle([ex,16,ex+1,18],fill=OL); q.point((ex,16),fill='#ffffff')
    if cap: q.rectangle([10,3,27,9],fill=cap[1],outline=OL); q.line([11,4,26,4],fill=cap[2]); q.rectangle([25,8,32,10],fill=cap[0],outline=OL)
    if apron: q.rectangle([15,24,24,35],fill=apron,outline=OL); q.line([17,29,22,29],fill=OL)
    if face<0: k=flip(k)
    im.alpha_composite(k,(int(x-(19 if face>0 else 26)),int(y-43)))
def shadow(d,x,y,w,c): d.ellipse([x-w,y-2,x+w,y+2],fill=c)
def lamp(d,x,y0,y): d.line([x,y0,x,y],fill='#3a2a2a'); d.polygon([(x-3,y),(x+3,y),(x+7,y+5),(x-7,y+5)],fill='#4a2a1c'); d.rectangle([x-4,y+6,x+4,y+7],fill='#ffe08a')
def lantern(d,x,y0,y1): post(d,x,y0,y1,('','#b9743c','#dc9a58'),3); d.rectangle([x-3,y0-8,x+5,y0],fill='#4a2a1c'); d.rectangle([x-1,y0-6,x+3,y0-1],fill='#ffe08a')
def outdoor(sky,hz,hills,grass,seed,clouds):
    im=Image.new('RGBA',(W,H)); dith(im,(0,0,W,hz),SKY[sky]); r=random.Random(seed)
    for cx in range(20,W,110):
        cy=r.randrange(8,24); s=r.uniform(.7,1.2)
        im.alpha_composite(render([(cx-10*s,cy+3,5*s,cx+12*s,cy+3,4.5*s,'c',0),(cx-3*s,cy-1,7*s,cx,cy,7*s,'c',0),(cx+6*s,cy,5.5*s,cx+6*s,cy+1,5*s,'c',0)],W,H,{'c':clouds},None))
    d=ImageDraw.Draw(im)
    for x in range(W):
        for (b,a1,p1,a2,p2),c,e in hills:
            y=int(b+a1*math.sin(x/p1)+a2*math.sin(x/p2+1)); d.line([x,y,x,H],fill=c); d.point((x,y),fill=e)
    d.rectangle([0,hz,W,H],fill=grass[0])
    for _ in range(900): x,y=r.randrange(W),r.randrange(hz+1,H); d.line([x,y,x,y+1],fill=r.choice(grass[1:]))
    return im
def tree(im,x,y,s,g=G):
    im.alpha_composite(render([(x,y,4*s,x,y-20*s,3*s,'t',0),(x-9*s,y-26*s,8*s,x-8*s,y-24*s,8*s,'g',1),(x+9*s,y-25*s,8*s,x+8*s,y-23*s,8*s,'g',1),(x,y-34*s,10*s,x,y-31*s,10*s,'g',1)],W,H,{'t':['#4a2a1c','#7a4524','#a5683a'],'g':g},'#1a3a2c',1.1,inner=False))
def mini_glove(im,x,y,c=RED,s=14): im.alpha_composite(glove(s,[c[0],c[1],c[2],'#ff9a84' if c is RED else '#b0d0ff'],['#c9b088','#fff3d6','#ffffff'],OL),(int(x),int(y)))
GRASS=('#6cbf4b','#58a83e','#86d45e','#58a83e')
# ---- Borden: trainer legt het planbord uit ----
def borden():
    im=outdoor('blauw',58,[((44,6,23,3,9),'#7fbf8a','#a8dca0'),((52,4,17,2,7),'#57a560','#86cc72')],GRASS,3,['#a9d5ea','#e4f6fa','#ffffff']); d=ImageDraw.Draw(im); r=random.Random(2)
    for x in range(0,W,8): d.rectangle([x,58,x+4,70],fill='#4a2a1c'); d.rectangle([x+1,59,x+3,69],fill='#dc9a58')
    d.rectangle([0,62,W,63],fill='#b9743c')
    for x,s in ((30,1.2),(140,1),(250,1.25),(345,1),(640,1.1),(745,1.25),(850,1),(935,1.15)): tree(im,x,78,s)
    def board(x0,x1,y0,y1,cols):
        d=ImageDraw.Draw(im)
        for px in (x0+5,x1-8): post(d,px,y1-2,y1+13,('','#b9743c','#dc9a58'),4)
        rect(d,x0,y0,x1,y1,'#b9743c'); d.line([x0+1,y0+1,x1-1,y0+1],fill='#f0b878'); rect(d,x0+3,y0+3,x1-3,y1-3,'#fbe9c0')
        cw=(x1-x0-6)/len(cols)
        for i,(c,n) in enumerate(cols):
            a=int(x0+4+i*cw); b=int(x0+2+(i+1)*cw); d.rectangle([a,y0+4,b,y0+7],fill=c)
            if i: d.line([a-1,y0+4,a-1,y1-4],fill='#dcbf88')
            for k in range(n):
                yy=y0+10+k*9
                if yy+7>y1-4: break
                d.rectangle([a+1,yy,b-1,yy+7],fill='#ffffff',outline='#a08050'); d.rectangle([a+3,yy+2,a+5,yy+4],fill=c); d.line([a+7,yy+3,b-4,yy+3],fill='#8a7a6a'); d.line([a+3,yy+6-1,b-6,yy+5],fill='#c0b0a0')
    C=['#d6453f','#ffb300','#2f5fc4','#2f8045']
    board(432,532,33,78,[(C[0],4),(C[1],2),(C[2],3),(C[3],3)])
    # affiches langs het hek
    for x,c in ((290,RED),(612,BLU),(700,RED),(200,BLU)):
        d=ImageDraw.Draw(im); rect(d,x,44,x+22,72,'#fff3d6'); d.rectangle([x+2,46,x+20,49],fill=c[1]); mini_glove(im,x+4,51,c); ImageDraw.Draw(im).line([x+4,68,x+18,68],fill='#8a7a6a')
    d=ImageDraw.Draw(im)
    for x in (412,551,574): shadow(d,x,93,11,'#4d9638')
    man(im,411,93,SK[0],HR[3],['#1f5a3a','#2f8045','#55ab4c'],arms='wijs',cap=RED)
    d=ImageDraw.Draw(im); d.line([427,69,438,60],fill='#4a2a1c'); d.line([428,69,439,60],fill='#dc9a58')
    man(im,556,95,SK[1],HR[1],SK[1],RED,SH[2],face=-1); man(im,590,93,SK[2],HR[2],SH[1],BLU,arms='hoog',face=-1)
    # springtouw, banden, halters
    d=ImageDraw.Draw(im)
    for x in (330,790,90):
        for k in range(3): d.ellipse([x,84-k*5,x+20,92-k*5],fill='#2c2636',outline='#17131f'); d.ellipse([x+6,86-k*5,x+14,89-k*5],fill='#4a4258')
    for x in (660,880,170): d.rectangle([x,88,x+18,89],fill='#8a8a9a'); [rect(d,x+q,83,x+q+4,94,'#3a3444','#17131f') for q in (0,14)]
    lantern(d,424,34,92); lantern(d,541,34,92)
    return im
# ---- CRUD: kleedkamer ----
def crud():
    im=Image.new('RGBA',(W,H),'#e8dcc0'); d=ImageDraw.Draw(im); r=random.Random(5)
    for y in range(0,34,6):
        d.line([0,y,W,y],fill='#d0c09c')
        for x in range((y//6%2)*6,W,12): d.line([x,y,x,y+5],fill='#d0c09c')
    d.rectangle([0,28,W,31],fill='#2f8fae'); d.line([0,28,W,28],fill='#7ad0d8')
    for x in range(35,W,180):
        rect(d,x,5,x+44,23,'#8fd6f0'); dith(im,(x+1,6,x+44,23),SKY['blauw']); d=ImageDraw.Draw(im); d.line([x+22,5,x+22,23],fill='#4a2a1c'); rect(d,x-2,23,x+46,26,'#dc9a58')
    # kluisjes
    cols=[['#1b5a7a','#2f8fae','#7ad0d8'],['#1c2f6e','#2f5fc4','#6fa4f0'],['#7a1526','#c42a34','#ee5a4e'],['#7a4a12','#d08a2a','#ffc65a']]
    for i,x in enumerate(range(6,W-6,18)):
        if 474<=x<=509: continue
        c=cols[[0,0,1,0,2,0,3,1][i%8]]; rect(d,x,32,x+17,80,c[1],'#22303a'); d.line([x+1,33,x+1,79],fill=c[2]); d.line([x+16,33,x+16,79],fill=c[0])
        for y in (37,40,43): d.line([x+5,y,x+12,y],fill=c[0])
        d.rectangle([x+6,48,x+11,51],fill='#fff3d6'); d.rectangle([x+13,57,x+14,60],fill='#ffd75a')
    # open kast in het midden, met spullen op planken
    rect(d,474,32,527,80,'#3a2a2a','#22303a'); c=cols[0]
    d.polygon([(474,32),(464,35),(464,84),(474,80)],fill=c[1],outline='#22303a'); d.polygon([(527,32),(537,35),(537,84),(527,80)],fill=c[1],outline='#22303a')
    for y in (47,63): d.rectangle([475,y,526,y+1],fill='#dc9a58')
    mini_glove(im,477,34); mini_glove(im,493,34,BLU); mini_glove(im,509,34)
    d=ImageDraw.Draw(im)
    for i,cc in enumerate(('#fff3d6','#6fa4f0','#fff3d6','#ee5a4e')): d.rectangle([478,60-i*3,492,62-i*3],fill=cc,outline='#8a7a6a')
    for x in (499,511):  # bekers
        d.rectangle([x,52,x+7,57],fill='#ffd75a',outline='#7a4a12'); d.rectangle([x+3,58,x+4,60],fill='#e8a020'); d.rectangle([x+1,61,x+6,62],fill='#7a4524'); d.point((x+2,54),fill='#fff6cf')
    for x,cc in ((479,'#c42a34'),(491,'#2f5fc4'),(503,'#ffd75a'),(515,'#2f8045')): rect(d,x,68,x+9,79,'#dc9a58'); d.rectangle([x+2,71,x+7,74],fill=cc)
    # vloer
    for y in range(81,H):
        for x in range(W):
            t=(int((x-480)*(1-(y-81)*.012)//12)+(y-81)//7)%2; im.putpixel((x,y),(*hx('#b8a888' if t else '#d8c8a4'),255))
    d=ImageDraw.Draw(im); d.line([0,81,W,81],fill='#22303a')
    # banken
    for x in (396,546,150,280,690,820):
        w=52 if x!=396 else 46; rect(d,x,84,x+w,87,'#dc9a58'); [rect(d,x+q,88,x+q+2,96,'#7a4524') for q in (4,w-8)]
    man(im,556,90,SK[1],HR[1],SK[1],RED,SH[1],sit=True,face=-1)
    d=ImageDraw.Draw(im); d.rectangle([549,68,561,71],fill='#ffffff',outline='#a08050')
    man(im,443,97,SK[2],HR[2],['#5a5a6a','#a9a9b8','#dcdce6'],arms='wijs')
    d=ImageDraw.Draw(im); rect(d,455,66,466,79,'#fff3d6'); d.rectangle([458,65,463,67],fill='#8a8a9a'); [d.line([457,y,464,y],fill='#8a7a6a') for y in (70,73,76)]
    # tassen, wasmand
    for x,c in ((404,RED),(300,BLU),(705,RED),(170,BLU),(840,RED)): R_(im,(x,80,4.6,x+14,80,4.6,'b',0),ramps={'b':c}); q=ImageDraw.Draw(im); q.arc([x+2,70,x+12,82],180,360,fill='#17131f')
    for x in (620,240,760): d=ImageDraw.Draw(im); d.polygon([(x,82),(x+24,82),(x+21,96),(x+3,96)],fill='#dc9a58',outline='#4a2a1c'); [d.line([x+2,y,x+22,y],fill='#b9743c') for y in (86,90)]; R_(im,(x+6,80,4,x+17,80,4,'w',0),ramps={'w':['#a9b8c8','#e4ecf4','#ffffff']},ol='#4a4a5a')
    d=ImageDraw.Draw(im)
    for x in (120,300,420,535,660,840): lamp(d,x,0,14 if x not in(420,535) else 22)
    return im
# ---- Kilometers: hardlopen langs de paaltjes ----
def km():
    LG=('#8cc85a','#74b248','#a6dc70','#74b248')
    im=outdoor('ochtend',56,[((36,8,31,4,13),'#a8b4d8','#d0d8ee'),((47,5,27,3,11),'#8cc0a0','#b4dcbc')],LG,8,['#e8c8d8','#fbe6e6','#ffffff']); d=ImageDraw.Draw(im); r=random.Random(6)
    d.ellipse([528,38,550,60],fill='#fff6cf')
    for x in range(W): y=int(54+3*math.sin(x/19)); d.line([x,y,x,66],fill='#74b87c'); d.point((x,y),fill='#a0d89a')
    d.rectangle([0,62,W,68],fill='#8cc85a')
    # sloot en molens
    d.rectangle([0,63,W,67],fill='#5a9ad0'); [d.line([x,64+(x//7)%3,x+5,64+(x//7)%3],fill='#b0dcf4') for x in range(0,W,13)]
    def mill(x,s=1):
        d=ImageDraw.Draw(im); d.polygon([(x-5*s,38),(x+5*s,38),(x+8*s,63),(x-8*s,63)],fill='#7a4524',outline='#3a1e14'); d.polygon([(x-4*s,39),(x-1,39),(x-3,62),(x-7*s,62)],fill='#a5683a'); d.polygon([(x-6*s,38),(x,31),(x+6*s,38)],fill='#4a2a1c'); d.rectangle([x-2,55,x+2,62],fill='#3a1e14'); d.rectangle([x-2,45,x+1,48],fill='#ffe08a')
        for a in (25,115,205,295):
            q=math.radians(a); ex,ey=x+19*math.cos(q),37+19*math.sin(q); d.line([x,37,ex,ey],fill='#3a1e14'); nx,ny=-math.sin(q)*4,math.cos(q)*4
            d.polygon([(x+5*math.cos(q),37+5*math.sin(q)),(ex,ey),(ex+nx,ey+ny),(x+5*math.cos(q)+nx,37+5*math.sin(q)+ny)],fill='#fff3d6',outline='#7a4524')
    for x in (566,250,760,60): mill(x)
    # koeien
    for x in (330,690,870,150): R_(im,(x,72,4,x+9,72,4,'k',0),(x+14,70,2.6,x+15,70,2.6,'k',1),ramps={'k':['#b8b8c8','#ffffff','#ffffff']}); q=ImageDraw.Draw(im); q.rectangle([x+1,70,x+4,73],fill='#2c2636'); q.rectangle([x+7,69,x+9,71],fill='#2c2636'); [q.line([x+k,76,x+k,79],fill='#2c2636') for k in (0,8)]
    # weg
    d=ImageDraw.Draw(im); d.rectangle([0,80,W,97],fill='#8a8494'); d.line([0,80,W,80],fill='#5a5266'); d.line([0,81,W,81],fill='#c0b8c8'); d.line([0,97,W,97],fill='#5a5266')
    for _ in range(500): d.point((r.randrange(W),r.randrange(82,97)),fill=r.choice(['#7a7484','#9a94a4']))
    for x in range(0,W,24): d.rectangle([x,89,x+12,90],fill='#fff3d6')
    # kilometerpaaltjes 1..9
    F={'0':'757','1':'262','2':'736','3':'737'}
    DG={1:['.#.','##.','.#.','.#.','###'],2:['##.','..#','.#.','#..','###'],3:['##.','..#','.#.','..#','##.'],4:['#.#','#.#','###','..#','..#'],5:['###','#..','##.','..#','##.'],6:['.##','#..','###','#.#','###'],7:['###','..#','.#.','.#.','.#.'],8:['###','#.#','###','#.#','###']}
    for n,x in ((1,20),(2,118),(3,215),(4,305),(5,520),(6,640),(7,735),(8,835)):
        d=ImageDraw.Draw(im); d.rectangle([x,58,x+14,83],fill='#4a2a1c'); d.rectangle([x+1,59,x+13,82],fill='#fff3d6'); d.rectangle([x+1,59,x+13,62],fill='#d6453f')
        for j,row in enumerate(DG[n]):
            for i,ch in enumerate(row):
                if ch=='#': d.rectangle([x+4+i*2,65+j*2,x+5+i*2,66+j*2],fill='#2a1420')
        d.line([x+3,78,x+11,78],fill='#8a7a6a'); d.line([x+3,80,x+11,80],fill='#8a7a6a')
    # trainer op de fiets
    d=ImageDraw.Draw(im); bx=404
    for x in (482,bx+12): shadow(d,x,95,15,'#6a6474')
    for cx in (bx,bx+26): d.ellipse([cx-7,80,cx+7,94],outline='#17131f',width=2); d.line([cx-4,87,cx+4,87],fill='#c0b8c8'); d.line([cx,83,cx,91],fill='#c0b8c8')
    d.line([bx,87,bx+8,77,bx+22,77,bx+12,87,bx,87],fill='#c42a34',width=2); d.line([bx+8,77,bx+12,87],fill='#c42a34',width=2); d.line([bx+26,87,bx+22,72],fill='#c42a34',width=2); d.line([bx+20,71,bx+25,71],fill='#17131f',width=2); d.rectangle([bx+4,74,bx+11,76],fill='#17131f')
    man(im,bx+7,89,SK[0],HR[3],['#1f5a3a','#2f8045','#55ab4c'],arms='werk',cap=BLU,sit=True)
    d=ImageDraw.Draw(im); d.ellipse([bx+10,85,bx+15,90],outline='#17131f')
    # hardloper, zweet en stof
    man(im,481,93,SK[0],HR[0],['#5a5a6a','#a0a0b0','#d4d4e0'],RED,['#3a3a4a','#6a6a7e','#9a9aae'],arms='ren',run=True,hood=True)
    d=ImageDraw.Draw(im)
    for x,y in ((456,60),(452,66),(458,54)): d.line([x,y,x+3,y],fill='#ffffff')
    for x,y,q in ((462,92,3),(455,93,2),(449,92,1)): d.ellipse([x-q,y-q,x+q,y+q],fill='#e4dcc8')
    for x in range(5,W,37): d.point([(x,75),(x+2,75),(x+1,74),(x+1,76)],fill=r.choice(['#ff5a5a','#ffd75a','#ff9ad0'])); d.line([x+1,77,x+1,78],fill='#2f8045')
    for x in (372,590,690,180): d=ImageDraw.Draw(im); lantern(d,x,46,80)
    return im
# ---- Content: persconferentie ----
def content():
    im=Image.new('RGBA',(W,H),'#5a1a3a'); d=ImageDraw.Draw(im); r=random.Random(12)
    for x in range(W):
        k=(x%14); c=['#4a1430','#6e1e42','#8e2a52','#a83a62','#8e2a52','#6e1e42','#4a1430'][k//2]; d.line([x,0,x,72],fill=c)
    d.rectangle([0,0,W,5],fill='#7a1a44'); 
    for x in range(0,W,20): d.pieslice([x-2,-4,x+22,13],0,180,fill='#c42a5a',outline='#4a1430')
    d.line([0,4,W,4],fill='#ffd75a')
    # sponsorwand
    rect(d,398,18,566,74,'#2a3a6e','#17131f'); d.rectangle([400,20,564,72],fill='#3a4f8e')
    for j,y in enumerate(range(22,66,17)):
        for x in range(404+(j%2)*14,552,28): mini_glove(im,x,y,RED if ((x-404)//28+j)%2 else BLU,13)
    d=ImageDraw.Draw(im)
    for x in (70,250,640,820):  # affiches
        rect(d,x,20,x+58,68,'#ffd75a','#17131f'); d.rectangle([x+2,22,x+56,66],fill='#fff3d6'); d.rectangle([x+2,22,x+56,29],fill='#d6453f'); mini_glove(im,x+6,36,RED,18); im.alpha_composite(flip(glove(18,[*BLU,'#b0d0ff'],['#c9b088','#fff3d6','#ffffff'],OL)),(x+34,36)); d=ImageDraw.Draw(im); d.line([x+27,42,x+29,48,x+31,42],fill=OL); d.line([x+8,60,x+50,60],fill='#8a7a6a')
    # podium
    d.rectangle([0,72,W,H],fill='#7a4524'); d.line([0,72,W,72],fill='#17131f'); d.line([0,73,W,73],fill='#dc9a58')
    for y in range(78,H,6): d.line([0,y,W,y],fill='#5a3220')
    # boksers en presentator achter de tafel
    man(im,430,81,SK[1],HR[1],['#1c2f6e','#2f5fc4','#6fa4f0'],BLU,arms='hoog')
    man(im,484,81,SK[2],HR[2],['#17131f','#3a3444','#5a5266'],arms='rust')
    man(im,540,81,SK[0],HR[0],RED,RED,arms='hoog',face=-1)
    d=ImageDraw.Draw(im); d.polygon([(481,62),(487,62),(484,71)],fill='#ffffff'); d.line([484,63,484,70],fill='#d6453f')
    # gouden riem en microfoons op tafel
    rect(d,408,75,562,90,'#d6453f','#4a1a22'); d.rectangle([406,72,564,75],fill='#fff3d6',outline='#4a1a22')
    for x in range(414,560,12): d.line([x,77,x,89],fill='#a82a34')
    rect(d,464,79,504,87,'#7a1526','#3a1420'); d.ellipse([476,76,492,90],fill='#ffd75a',outline='#3a1420'); d.ellipse([480,79,488,87],fill='#fff0a0',outline='#b06a00')
    for x,c in ((445,'#2f5fc4'),(452,'#ffb300'),(470,'#2f8045'),(498,'#d6453f'),(520,'#ffb300'),(527,'#2f5fc4')): d.line([x,72,x+1,66],fill='#17131f'); d.rectangle([x-1,62,x+3,66],fill=c,outline='#17131f')
    # fotografen vooraan, op de rug
    for i,x in enumerate(list(range(20,380,34))+[396,424,556,584]+list(range(612,W,34))):
        c=r.choice([['#1b3a4a','#2a5a6a','#3a7a8a'],['#3a2a4a','#5a3f6e','#7a5a8e'],['#4a3a1a','#7a5f2a','#a5843a']]); y=97 if 380<x<600 else 94
        R_(im,(x-3,y+4,5.5,x+4,y+4,5.5,'t',0),(x,y-7,5.6,x,y-6,5.6,'h',1),ramps={'t':c,'h':r.choice(HR)})
        if i%2==0:
            d=ImageDraw.Draw(im); q=x+9; rect(d,q-4,y-13,q+5,y-7,'#3a3444','#17131f'); d.rectangle([q-1,y-16,q+3,y-14],fill='#dcdce6')
            if i%4==0 or x in(396,556):
                fx,fy=q+1,y-19
                for a in range(0,360,45):
                    for rr in range(1,6 if a%90 else 9): d.point((int(fx+rr*math.cos(math.radians(a))),int(fy+rr*math.sin(math.radians(a)))),fill='#fff6cf')
                d.ellipse([fx-2,fy-2,fx+2,fy+2],fill='#ffffff')
    d=ImageDraw.Draw(im)
    for x in (386,574): d.line([x,30,x,72],fill='#17131f'); d.polygon([(x-5,24),(x+5,24),(x+3,32),(x-3,32)],fill='#3a3444',outline='#17131f'); d.rectangle([x-3,29,x+3,31],fill='#ffe08a')
    for x in (160,330,730,900): lamp(d,x,0,14)
    return im
# ---- Instellingen: werkplaats van de materiaalman ----
def instellingen():
    im=Image.new('RGBA',(W,H),'#a5683a'); d=ImageDraw.Draw(im); r=random.Random(21)
    for y in range(0,76,9):
        d.rectangle([0,y,W,y+7],fill=['#a5683a','#9a5f34'][y//9%2]); d.line([0,y+8,W,y+8],fill='#6a3c20'); d.line([0,y,W,y],fill='#b97a48')
        for x in range((y*7)%60,W,83): d.line([x,y,x,y+7],fill='#6a3c20'); d.point((x+3,y+4),fill='#4a2a1c')
    d.rectangle([0,76,W,H],fill='#8a8078')
    for y in range(76,H,8):
        d.line([0,y,W,y],fill='#6a625c')
        for x in range((y//8%2)*11,W,22): d.line([x,y,x,y+7],fill='#6a625c')
    for x in (20,216,700,890): rect(d,x,16,x+34,42,'#8fd6f0'); dith(im,(x+1,17,x+34,42),SKY['blauw']); d=ImageDraw.Draw(im); d.line([x+17,16,x+17,42],fill='#4a2a1c'); d.line([x,29,x+34,29],fill='#4a2a1c'); rect(d,x-2,42,x+36,45,'#dc9a58')
    def gear(x,y,R0,c):
        for a in range(0,360,45): q=math.radians(a); cx,cy=x+(R0+1)*math.cos(q),y+(R0+1)*math.sin(q); d.rectangle([cx-2,cy-2,cx+2,cy+2],fill=c[1],outline='#2a1420')
        d.ellipse([x-R0,y-R0,x+R0,y+R0],fill=c[1],outline='#2a1420'); d.arc([x-R0+1,y-R0+1,x+R0-1,y+R0-1],180,300,fill=c[2]); d.ellipse([x-R0//2,y-R0//2,x+R0//2,y+R0//2],fill='#6a3c20',outline='#2a1420')
    BR=['#7a4a12','#e8a020','#ffd75a']; ST=['#5a5a6a','#a9a9b8','#dcdce6']
    # gereedschapsbord
    rect(d,450,32,524,62,'#dc9a58'); [d.point((x,y),fill='#a5683a') for x in range(454,522,5) for y in range(35,61,5)]
    d.rectangle([457,36,460,38],fill='#a9a9b8'); d.rectangle([455,35,463,39],fill='#a9a9b8',outline='#2a1420'); d.rectangle([458,40,460,56],fill='#7a4524',outline='#2a1420')   # hamer
    d.rectangle([471,42,473,57],fill='#a9a9b8',outline='#2a1420'); d.ellipse([468,35,476,43],fill='#a9a9b8',outline='#2a1420'); d.rectangle([471,34,473,38],fill='#dc9a58')          # sleutel
    d.rectangle([483,35,485,46],fill='#dcdce6',outline='#2a1420'); d.rectangle([481,47,487,57],fill='#d6453f',outline='#2a1420')                                                   # schroevendraaier
    d.line([496,36,503,50],fill='#dcdce6',width=2); d.line([503,36,496,50],fill='#a9a9b8',width=2); d.ellipse([492,50,498,57],outline='#2f5fc4',width=2); d.ellipse([501,50,507,57],outline='#2f5fc4',width=2)  # schaar
    d.ellipse([511,39,521,49],fill='#ffb300',outline='#2a1420'); d.ellipse([514,42,518,46],fill='#7a4524')                                                                       # tape
    gear(544,47,10,BR); gear(561,62,7,ST); gear(393,50,8,ST)
    for x in (110,330,630,800):  # planken met blikken en handschoenen
        rect(d,x-4,58,x+62,61,'#dc9a58')
        for i,c in enumerate((RED,BLU,None,SH[2])):
            if c: d.rectangle([x+i*15,48,x+i*15+10,57],fill=c[1],outline='#2a1420'); d.line([x+i*15+1,51,x+i*15+9,51],fill='#fff3d6')
            else: mini_glove(im,x+i*15-1,44); d=ImageDraw.Draw(im)
        gear(x+12,34,8,BR); gear(x+30,40,6,ST)
    # werkbank
    def bench(x0,x1):
        d.rectangle([x0,75,x1,79],fill='#dc9a58',outline='#4a2a1c'); d.line([x0+1,76,x1-1,76],fill='#f0b878')
        for px in (x0+4,x1-9): d.rectangle([px,80,px+5,96],fill='#7a4524',outline='#4a2a1c')
        rect(d,x0+22,80,x1-22,88,'#b9743c'); d.rectangle([(x0+x1)//2-3,83,(x0+x1)//2+3,84],fill='#ffd75a')
    man(im,430,93,SK[0],HR[3],['#3a4a6e','#5a76a8','#8aa8d8'],arms='werk',apron='#c9a06a')
    d=ImageDraw.Draw(im); d.rectangle([429,65,433,69],outline='#ffd75a'); d.rectangle([435,65,439,69],outline='#ffd75a')
    bench(446,556); d=ImageDraw.Draw(im)
    im.alpha_composite(glove(27,['#7a1526','#c42a34','#ee5a4e','#ff9a84'],['#c9b088','#fff3d6','#ffffff'],OL),(449,51)); d=ImageDraw.Draw(im)
    d.line([447,78,452,70],fill='#dcdce6'); [d.line([462+k*3,71,464+k*3,68],fill='#fff3d6') for k in range(4)]
    rect(d,482,68,500,74,'#5a5a6a','#17131f'); d.rectangle([484,64,487,68],fill='#a9a9b8',outline='#17131f'); d.rectangle([495,64,498,68],fill='#a9a9b8',outline='#17131f'); d.line([488,66,494,66],fill='#ffd75a')  # bankschroef
    d.ellipse([507,66,516,75],fill='#d6453f',outline='#2a1420'); d.ellipse([510,69,513,72],fill='#7a1526')  # garen
    rect(d,524,64,536,74,'#2f5fc4','#17131f'); d.rectangle([526,61,534,64],fill='#a9a9b8',outline='#17131f'); d.line([526,68,534,68],fill='#fff3d6')
    # speedball op statief
    for x in (606,290,760): post(d,x,40,95,ST,3); d.rectangle([x-12,38,x+6,41],fill='#7a4524',outline='#2a1420'); R_(im,(x-6,47,2,x-6,53,4.6,'r',0),ramps={'r':RED}); d=ImageDraw.Draw(im); rect(d,x-8,94,x+10,97,'#5a5a6a','#17131f')
    for x in (60,180,660,850): rect(d,x,78,x+26,95,'#dc9a58'); d.line([x,78,x+26,95],fill='#b9743c'); d.line([x+26,78,x,95],fill='#b9743c')
    for x in (145,350,620,800): lamp(d,x,0,12)
    lamp(d,484,0,20); lamp(d,434,0,24)
    return im
ALL={'borden':(borden,58,[(480,55,66,1),(416,70,34,1),(560,72,34,1)],(608,14)),'crud':(crud,28,[(500,58,64,1),(420,60,40,.9),(560,62,40,.9)]+[(x,45,42,.8) for x in (120,300,680,840)],None),
 'km':(km,56,[(x+1,72,30,.9) for x in (590,690,180)]+[(478,80,42,1),(412,80,38,1)],(539,46)),'content':(content,0.001,[(484,55,96,1)]+[(x,45,46,.85) for x in (110,290,680,860)],None),
 'instellingen':(instellingen,43,[(490,58,72,1),(430,62,36,1)]+[(x,50,46,.85) for x in (145,350,620,800)],None)}
for n,(f,hz,l,m) in ALL.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    im=f(); out(im,n+'-dag'); out(night(im,hz,l,m),n+'-nacht')
