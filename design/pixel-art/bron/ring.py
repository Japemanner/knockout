"""Uren: boksring in het dorp (dag/nacht) en voortgangssprites bokszak, handschoen, riem."""
import os,re
HIER=os.path.dirname(os.path.abspath(__file__))
w=open(HIER+'/wide.py').read()
exec(w.split("# bestaande scene")[0])          # helpers uit art.py + out()
exec(re.search(r"def night\(.*?\n    return im2\n",w,re.S).group(0))
out0=out
def out(im,n,k=2):
    if n.startswith('ring'): im=im.resize((im.width*k,im.height*k),0).convert('RGB').quantize(128,dither=0); im.save(OUT+n+'.png',optimize=True); print(n,im.size,os.path.getsize(OUT+n+'.png'))
    else: out0(im,n,k)
W,H=960,80; HZ=40; CX=480; BX=CX+15
RED=['#7a1526','#c42a34','#ee5a4e']; BLU=['#1c2f6e','#2f5fc4','#6fa4f0']; OL='#2a1420'
SK=[['#c97a4e','#f2b583','#ffdcb0'],['#5a2f1c','#9a5a34','#c98a58'],['#a5552a','#e79a5b','#ffd09a']]
HR=[['#3a1e14','#6e3a1e','#a3602c'],['#17131f','#2c2636','#4a4258'],['#8a4a12','#d08a2a','#ffc65a'],['#6a6a78','#a9a9b8','#dcdce6']]
SH=[['#1b5a7a','#2f8fae','#7ad0d8'],['#5a2a6a','#8a4a9a','#c08ad0'],['#7a4a12','#c98a2a','#f0c860'],['#1f5a3a','#2f8045','#55ab4c']]
def chibi(skin,hair,shorts,glv,punch=False):
    P=[(15,34,2.8,13,38,2.8,'b',0),(22,34,2.8,24,38,2.8,'b',0),(19,25,5.2,19,27,5.2,'s',1),(19,30,5.4,19,32,5.2,'j',1),(19,14,9.5,19,16,9.2,'s',2),(17,9.5,9,20,8.5,8.6,'h',3),(11,14,3,11,17,2.6,'h',3)]
    P+=[(24,26,2.4,33,24,2.4,'s',4),(36,23.5,4.6,37,23.5,4.4,'g',5),(25,27,3.9,26,26,3.9,'g',6)] if punch else [(26,25,4.2,27,24,4.1,'g',5),(30,22,4.1,31,21.5,4,'g',6)]
    k=render(P,44,44,dict(b=['#2a2a4a','#46507e'],j=shorts,s=skin,h=hair,g=glv),OL)
    q=ImageDraw.Draw(k)
    for x in (20,25): q.rectangle([x,16,x+1,19],fill=OL); q.point((x,16),fill='#ffffff')
    q.line([14,29,24,29],fill='#fff3d6'); return k
def fan(im,x,y,i,cheer=False):
    r=random.Random(i*7+x); P=[(x,y+9,4,x,y+13,4,'j',1),(x,y,4.6,x,y+1,4.4,'s',2),(x-.5,y-2.4,4.5,x+.5,y-2.6,4.4,'h',3)]
    if cheer: P=[(x-4,y+8,1.4,x-6.5,y,1.4,'s',0),(x+4,y+8,1.4,x+6.5,y,1.4,'s',0)]+P
    im.alpha_composite(render(P,W,H,dict(j=r.choice(SH+[RED,BLU]),s=r.choice(SK),h=r.choice(HR)),OL,inner=False))
    d=ImageDraw.Draw(im); d.point([(x-2,y+1),(x+1,y+1)],fill=OL)
def bag(im,x,top,c,s=1):
    d=ImageDraw.Draw(im); d.line([x,top,x,top+7],fill='#3a2a2a')
    im.alpha_composite(render([(x,top+12,4.6*s,x,top+24*s,4.6*s,'r')],W,H,{'r':c},'#3a1420')); d=ImageDraw.Draw(im); d.rectangle([x-4,top+15,x+3,top+16],fill='#fff3d6')
def post(d,x,y0,y1,c,w=4):
    d.rectangle([x-1,y0-1,x+w,y1],fill='#4a2a1c'); d.rectangle([x,y0,x+w-1,y1-1],fill=c[1]); d.line([x,y0,x,y1-1],fill=c[2])
def scene(sun):
    im=Image.new('RGBA',(W,H)); dith(im,(0,0,W,HZ),['#f7b267','#fbd58a','#fff0c0']); d=ImageDraw.Draw(im)
    d.ellipse([CX+66,5,CX+86,25],fill=sun)
    for x in range(W):
        y=int(29+4*math.sin(x/21+1)); d.line([x,y,x,H],fill='#8aa85a'); y=int(35+3*math.sin(x/13)); d.line([x,y,x,H],fill='#6c9a44')
    d.rectangle([0,HZ,W,H],fill='#6cbf4b'); r=random.Random(4)
    for _ in range(900): x,y=r.randrange(W),r.randrange(HZ+1,H); d.line([x,y,x,y+1],fill=r.choice(['#58a83e','#86d45e','#58a83e']))
    # huisjes op de achtergrond
    for x,wd,c in ((60,34,'#d6453f'),(205,40,'#3f7fb0'),(300,32,'#d6453f'),(640,36,'#3f7fb0'),(735,40,'#d6453f'),(880,34,'#3f7fb0')):
        d.rectangle([x,26,x+wd,46],fill='#4a2a1c'); d.rectangle([x+1,27,x+wd-1,45],fill='#dc9a58')
        for y in range(29,45,4): d.line([x+1,y,x+wd-1,y],fill='#b9743c')
        for i in range(12): d.line([x+7-i//2-3,15+i,x+wd-7+i//2+3,15+i],fill='#4a1a22' if i in(0,11) else c)
        for wx in (x+5,x+wd-12): d.rectangle([wx,31,wx+7,38],fill='#4a2a1c'); d.rectangle([wx+1,32,wx+6,37],fill='#ffe08a')
    def tree(x,y,s):
        im.alpha_composite(render([(x,y,4*s,x,y-20*s,3*s,'t',0),(x-9*s,y-26*s,8*s,x-8*s,y-24*s,8*s,'g',1),(x+9*s,y-25*s,8*s,x+8*s,y-23*s,8*s,'g',1),(x,y-34*s,10*s,x,y-31*s,10*s,'g',1)],W,H,{'t':['#4a2a1c','#7a4524','#a5683a'],'g':G},'#1a3a2c',1.1,inner=False))
    for x,y,s in ((22,56,1),(130,54,.8),(180,58,1),(275,55,.9),(352,56,1),(622,55,.9),(700,57,1),(800,54,.85),(860,58,1),(940,56,.9)): tree(x,y,s)
    # trainingsrekken met bokszakken
    d=ImageDraw.Draw(im)
    for x,cs in ((88,(RED,BLU)),(236,(BLU,RED)),(652,(RED,BLU)),(752,(BLU,RED)),(890,(RED,BLU))):
        d=ImageDraw.Draw(im); d.rectangle([x-1,35,x+42,38],fill='#4a2a1c'); d.rectangle([x,36,x+41,37],fill='#dc9a58')
        for px in (x,x+39): post(d,px,35,70,('','#b9743c','#dc9a58'),3)
        for i,c in enumerate(cs): bag(im,x+14+i*14,38,c,.95)
    # publiek achter de ring
    x0,x1=CX-88,CX+88
    for i,x in enumerate(range(x0-28,x1+36,13)): fan(im,x,31+(i*5)%4,i,i%3==1)
    pre=im.copy()
    # ring: vloer, rok, palen, touwen
    d=ImageDraw.Draw(im); bk,ft=46,64
    d.polygon([(x0+12,bk),(x1-12,bk),(x1,ft),(x0,ft)],fill='#f3e2b8',outline='#4a2a1c')
    for y in range(bk+1,ft):
        for x in range(x0,x1):
            if im.getpixel((x,y))[:3]==hx('#f3e2b8') and ((x+y*3)%11==0 and y%3==0): im.putpixel((x,y),(*hx('#dfc890'),255))
    d.ellipse([BX-26,50,BX+26,61],outline='#d6453f'); 
    d.rectangle([x0-2,ft,x1+2,75],fill='#4a1a22'); d.rectangle([x0-1,ft+1,x1+1,74],fill='#c42a34'); d.line([x0-1,ft+1,x1+1,ft+1],fill='#ee5a4e')
    for x in range(x0+4,x1-6,16): d.polygon([(x,68),(x+4,66),(x+8,68),(x+4,72)],fill='#ffd75a')
    for i,c in enumerate(('#d6453f','#fff3d6','#2f5fc4')): d.rectangle([x0+12,29+i*5,x1-12,29+i*5],fill=c)
    for px,c in ((x0+10,('','#c42a34','#ee5a4e')),(x1-13,('','#2f5fc4','#6fa4f0'))): post(d,px,25,bk+1,c,3)
    a=chibi(SK[0],HR[0],SH[0],RED,True); b=flip(chibi(SK[1],HR[1],SH[2],BLU))
    d.ellipse([BX-31,58,BX-7,63],fill='#c9ad72'); d.ellipse([BX+9,58,BX+33,63],fill='#c9ad72')
    comp(im,a,BX-38,20); comp(im,b,BX-3,20)
    d=ImageDraw.Draw(im)
    for i,c in enumerate(('#d6453f','#fff3d6','#2f5fc4')):
        dy=i*6
        for s,xa,xb in ((1,x0+11,x0+1),(-1,x1-12,x1-2)): d.line([xa,29+i*5,xb,38+dy],fill=c)
    for px,c in ((x0-2,('','#c42a34','#ee5a4e')),(x1-3,('','#2f5fc4','#6fa4f0'))): post(d,px,34,ft+3,c,5)
    ring=(np.asarray(im)!=np.asarray(pre)).any(-1)
    # kruk, emmer, bel
    d.rectangle([x0-22,64,x0-10,66],fill='#dc9a58',outline='#4a2a1c'); d.line([x0-20,67,x0-20,73],fill='#4a2a1c'); d.line([x0-12,67,x0-12,73],fill='#4a2a1c')
    d.polygon([(x1+10,65),(x1+20,65),(x1+18,74),(x1+12,74)],fill='#8fb4c8',outline='#3a2a2a'); d.line([x1+11,65,x1+19,65],fill='#d8f3ee')
    # lichtmasten
    for x in (x0-46,x1+42):
        post(d,x,8,72,('','#b9743c','#dc9a58'),3); d.rectangle([x-3,3,x+5,9],fill='#4a2a1c'); d.rectangle([x-2,4,x+4,8],fill='#ffe08a')
    # vlaggetjes boven de ring
    cols=['#d6453f','#ffd75a','#2f5fc4','#fff3d6']
    for (xa,xb) in ((x0-44,CX),(CX,x1+44)):
        for x in range(xa,xb):
            t=(x-xa)/(xb-xa); y=int(3+4*4*t*(1-t)*1.6); d.point((x,y),fill='#4a2a1c')
            if (x-xa)%9<5: h=[2,4,5,4,2][(x-xa)%9]; d.line([x,y+1,x,y+h],fill=cols[(x-xa)//9%4])
    for _ in range(40):
        x,y=r.randrange(W),r.randrange(60,H-3)
        if x0-26<x<x1+26: continue
        d.point([(x-1,y),(x+1,y),(x,y-1),(x,y+1)],fill=r.choice(['#ff7a9a','#fff0a0','#ffffff'])); d.point((x,y),fill='#ffb300')
    return im,ring
def pad(im,top,cloud,stars=False):
    # 20 rijen extra lucht, zodat het titelbord op mobiel boven de boksers blijft
    o=Image.new('RGBA',(W,H+20),top); d=ImageDraw.Draw(o); q=random.Random(11)
    if stars:
        for _ in range(60): d.point((q.randrange(W),q.randrange(20)),fill='#e6ebff')
    o.paste(im,(0,20))
    for cx in range(30,W,95):
        cy=q.randrange(8,16); s=q.uniform(.6,.9)
        o.alpha_composite(render([(cx-10*s,cy+3,4*s,cx+12*s,cy+3,3.5*s,'c',0),(cx-3*s,cy,5.5*s,cx,cy,5.5*s,'c',0)],W,H+20,{'c':cloud},None))
    return o
day,_=scene('#fff8dc'); out(pad(day,'#f7b267',['#f0a070','#fbd0a0','#fff0d0']),'ring-dag')
s2,ring=scene('#fbd58a'); n=night(s2,HZ,(CX+76,15))
# de ring staat 's nachts in het licht van de masten
A=np.asarray(n).copy(); D=np.asarray(s2); A[ring,:3]=(D[ring,:3]*np.array([.9,.84,.8])).astype(np.uint8); out(pad(Image.fromarray(A),'#0f1838',['#1a2650','#26356a','#354680'],True),'ring-nacht')
# voortgang per opdrachtgever
z=lambda:Image.new('RGBA',(24,24),(0,0,0,0))
a=z(); d=ImageDraw.Draw(a); d.rectangle([5,1,18,3],fill='#4a2a1c'); d.line([6,2,17,2],fill='#dc9a58'); d.line([11,4,9,7],fill='#3a2a2a'); d.line([12,4,14,7],fill='#3a2a2a')
a.alpha_composite(render([(12,11,4.8,12,17.5,4.8,'r')],24,24,{'r':RED},'#3a1420')); d=ImageDraw.Draw(a); d.rectangle([7,13,16,14],fill='#fff3d6'); out(a,'voortgang-1')
b=z(); b.alpha_composite(glove(24,['#7a1526','#c42a34','#ee5a4e','#ff9a84'],['#c9b088','#fff3d6','#ffffff'],'#3a1420')); out(b,'voortgang-2')
c=z(); d=ImageDraw.Draw(c); d.rectangle([0,8,23,16],fill='#3a1420'); d.rectangle([1,9,22,15],fill='#7a1526'); d.line([1,9,22,9],fill='#c42a34')
for x in (2,19): d.rectangle([x,10,x+2,14],fill='#ffd75a'); d.point((x+2,14),fill='#b06a00')
c.alpha_composite(render([(12,12,7.6,12,12,7.6,'g')],24,24,{'g':['#b06a00','#e8a020','#ffd75a','#fff0a0']},'#3a1420')); d=ImageDraw.Draw(c)
for pts in ([(12,7),(13,10),(16,10),(14,12),(15,16),(12,14),(9,16),(10,12),(8,10),(11,10)],): d.polygon(pts,fill='#c42a34')
out(c,'voortgang-3')
