"""Cuts "Kojima": python3 make.py [sound|cards|film] [half]   (needs out/voice/*.wav and the rendered shots)
Tools come from Nagata part 2 (../nagata2/make.py). New here: a racing engine made from two real recordings (sound/CREDITS.md), rain, tyres, hammers, the rolling year, a pencil sign, our own music."""
import sys,json,subprocess,pathlib,importlib.util,numpy as np,soundfile as sf,librosa
H=pathlib.Path(__file__).resolve().parent;_s=importlib.util.spec_from_file_location("part2",H.parent/"nagata2/make.py");p2=importlib.util.module_from_spec(_s);_s.loader.exec_module(p2)
OUT=H/"out";SR,FPS=p2.SR,p2.FPS;fx,fade,bp,nm,nz,tt,amb=p2.fx,p2.fade,p2.bp,p2.nm,p2.nz,p2.tt,p2.amb;Image,ImageDraw=p2.Image,p2.ImageDraw
SH=[(l.split()[0],round(float(l.split()[1])*FPS)) for l in open(H/"kojima_timing.txt") if l.strip() and l[0]!="#"];K={};f=0
for n,c in SH: K[n]=(f,f+c);f+=c
TOTAL=f;T=TOTAL/FPS;at=lambda n,d=0.:K[n][0]/FPS+d;dur=lambda n:(K[n][1]-K[n][0])/FPS
LEAD=.03;W=[];LN=[];t=LEAD
for l in json.load(open(H/"voice/words.json")): LN.append((l["shot"],t,l["len"]));W+=[(t+a,x,t+l["len"]) for a,x in l["words"]];t+=l["len"]+l["gap"]
KEEP={"Sunday","Friday","Friday's","Saturday","Kyoto","Formula","It's","I"}
SP=[("supposed to race","supposed to RACE",0),("on Sunday.","on SUNDAY",1),("It's Friday.","It's FRIDAY",1),("is unhurt.","is UNHURT",0),("is wrecked.","is WRECKED",1),("fourth fastest,","FOURTH fastest",1),("first Formula 1 race.","first Formula 1 race",0),("a spare body","a spare body",0),("for assembly.","for assembly",0),("one sheet","ONE SHEET",1),("of metal.","of metal",0),("was over.","was OVER",1),("to help.","to help",0),("Unpaid,","UNPAID",1),("Friday night,","Friday night",0),("Saturday night.","Saturday night",0),("forty hours","FORTY HOURS",1),("is back.","is BACK",1),("noticed something.","noticed SOMETHING",1),("thirty-six years later.","36 YEARS later",1),("start tenth.","start TENTH",1),("heavy rain.","HEAVY RAIN",1),("go straight.","go STRAIGHT",1),("finishes eleventh,","finishes ELEVENTH",1),("still running.","still running",0),("In 2012,","in 2012",0),("a little fuel,","a little FUEL",1),("of fire.","of FIRE",1),("didn't know.","didn't KNOW",1),("wasn't right","WASN'T RIGHT",1),("couldn't refuse.","COULDN'T REFUSE",1),("raced it?","RACED IT?",1)]
for k,v in dict(OUT=OUT,SH=SH,K=K,TOTAL=TOTAL,T=T,W=W,LN=LN,KEEP=KEEP,SP=SP).items(): setattr(p2,k,v)
p2.at=at;p2.dur=dur;p2.col=lambda s:p2.ORG if s=="HIS WORDS" else p2.GRN if s in("REPORTED","ON RECORD") else (232,236,246)
_card=p2.card
def card(q,rows): return _card(q,[None if r is None else (r[0],int(min(r[1],r[1]*890/p2.fnt(r[1]).getlength(r[0]))),r[2]) for r in rows])
p2.card=card
w=lambda s,k=0:[a for a,x,_ in W if x.startswith(s)][k]
# ---------------------------------------------------------------- stamps and cards. Every word is from the locked script
WH,AM,SF,RED=p2.WH,p2.AM,p2.SF,p2.RED;HW,RE,RP,OR="HIS WORDS","REENACTMENT","REPORTED","ON RECORD"
both=lambda s,a,b:[(s,a,b,48,20,.86),(RE,a,b,48,575,.86)]; one=lambda s,a,b:[(s,a,b,48,575 if s==RE else 20,.86)]
STAMPS=[*one(RE,0,at("rewind")),*one(OR,at("board"),at("roof")),*both(RP,at("roof"),at("chief")),*both(HW,at("chief"),at("lights")),*one(RE,at("lights"),at("join")),*both(HW,at("join"),at("friday")),*one(RE,at("friday"),at("notice")),*both(RP,at("notice"),at("secret")),*both(HW,at("secret"),at("row")),*one(OR,at("row"),at("start")),*both(HW,at("wander"),at("eleventh")),*one(OR,at("eleventh"),at("talk")),*both(HW,at("talk"),at("visor")),("OUR TRANSLATION",at("talk"),at("turns"),122,20,.80),*one(RE,at("visor"),T)]
FR=w("Friday")-.08;FU=w("fuel")-.06;KN=at("looks")
CARDS=[("in2",0,FR,205,[("RACE: IN 2 DAYS",92,WH)],None),("today",FR,at("step"),205,[("TODAY: FRIDAY",100,AM)],None),("driver",at("step"),at("hold"),205,[("DRIVER:",50,SF),("MASAHIRO HASEMI",84,WH)],None),
("where",at("rewind"),at("board"),175,[("KOJIMA.",84,AM),("FUJI, JAPAN, OCTOBER 1976",54,WH)],None),("fourth",at("board"),at("roof"),205,[("4TH FASTEST",108,AM)],None),
("evening",at("visit"),at("sheet"),205,[("FRIDAY EVENING",92,WH)],None),("kaira",at("chief"),at("lights"),175,[("CHIEF MECHANIC:",46,SF),("KIKUO KAIRA",88,WH)],None),
("garage",at("lights"),at("join"),205,[("A GARAGE",84,WH),("BESIDE THE TRACK",84,WH)],None),("unpaid",w("Unpaid")-.05,at("friday"),205,[("UNPAID",120,AM)],None),
("n1",at("friday"),at("saturday"),205,[("FRIDAY NIGHT",92,WH)],None),("n2",at("saturday"),at("satnight"),205,[("SATURDAY",92,AM)],None),("n3",at("satnight"),at("back"),205,[("SATURDAY NIGHT",92,WH)],None),
("sunday",at("back"),at("back",1.15),205,[("SUNDAY MORNING",92,WH)],None),("forty",at("back",1.15),at("notice"),205,[("ABOUT 40 HOURS",92,AM)],None),("noticed",at("notice",.35),at("secret"),175,[("HE NOTICED",92,WH),("SOMETHING",92,AM)],None),
("tenth",w("tenth")-.12,at("start"),205,[("STARTS 10TH",104,AM)],None),("straight",w("won't")-.5,at("eleventh"),205,[("WON'T GO",96,WH),("STRAIGHT",96,AM)],None),("last",w("eleventh")-.05,at("talk"),205,[("11TH.",112,AM),("LAST OF THE FINISHERS",62,WH)],None),
("talk12",at("talk"),at("drop"),262,[("AT A TALK, 2012",88,WH)],None),("fuel",FU,at("drop",1.45),262,[("A LITTLE FUEL",100,AM)],None),
("didnt",at("turns"),KN,215,[("HE DIDN'T KNOW",80,WH),("ABOUT THE LEAK",80,AM)],None),("knew",KN,at("helpers"),215,[("HE KNEW THE CAR",80,WH),("WASN'T RIGHT",80,AM)],None),("refuse",at("helpers"),at("visor"),215,[("HE COULDN'T REFUSE",82,AM)],None),("would",at("visor"),T,205,[("WOULD YOU",92,WH),("RACE IT?",100,AM)],None)]
def pencil(name,rows,ang=-2.5,box=None):
    """grey graphite letters with the grain of the paper in them; the second one keeps the same hand on a torn note"""
    f=[p2.fnt(z) for _,z in rows];wd=int(max(q.getlength(s) for q,(s,_) in zip(f,rows)))+90;hh=int(sum(z*1.2 for _,z in rows))+70;m=Image.new("L",(wd,hh),0);d=ImageDraw.Draw(m);y=35
    for q,(s,z) in zip(f,rows): d.text((wd/2,y+z*.6),s,font=q,fill=255,anchor="mm",stroke_width=0);y+=z*1.2
    a=np.asarray(m,float)/255;r=np.random.default_rng(4);X,Y=np.meshgrid(np.arange(wd),np.arange(hh));hat=.74+.26*np.sin((X+Y*.55)*.62+1.2*np.sin(Y*.05));g=np.clip(a*hat*(.80+.35*r.random(a.shape)),0,1)
    im=np.zeros((hh,wd,4),np.uint8);ink=(62,62,76)
    if box: bg=Image.new("RGBA",(wd,hh),(0,0,0,0));ImageDraw.Draw(bg).rounded_rectangle((4,4,wd-5,hh-5),10,fill=box);im=np.asarray(bg).copy();al=g[...,None];im[...,:3]=(im[...,:3]*(1-al)+np.array(ink)*al).astype(np.uint8)
    else: im[...,:3]=ink;im[...,3]=(g*255).astype(np.uint8)
    p=OUT/f"card_{name}.png";Image.fromarray(im).rotate(ang,expand=True,resample=Image.BICUBIC).save(p);return p,Image.open(p).width
def years():
    """1976 rolls to 2012, one picture for each step, two clicks a tenth"""
    a=at("secret",.30);b=w("thirty-six")+.55;ys=[1976+round(36*(1-(1-i/24)**1.6)) for i in range(25)];tm=[a+(b-a)*(i/24) for i in range(25)];R=[];last=None
    for y,u in zip(ys,tm):
        if y!=last: R.append([y,u]);last=y
    R[0][1]=at("secret");return [(y,u,(R[i+1][1] if i+1<len(R) else at("row"))) for i,(y,u) in enumerate(R)]
# ---------------------------------------------------------------- the engine: one real CC0 recording, cut, played slower or faster and filtered. Nothing synthesised, and not the Kojima
def load(p): y=librosa.load(H/"sound"/p,sr=SR,mono=True)[0];e=np.sqrt(np.convolve(y**2,np.ones(SR//5)/(SR//5),"same"));return np.clip(y/np.maximum(e,.03)*.12,-1,1)
REV=load("fs472610_preview_hq.mp3")
def eng(points,d,start=3.,src=None):
    """points: (second, speed of the recording)"""
    s=REV if src is None else src;x=tt(d);p=np.minimum(start*SR+np.cumsum(np.interp(x,*zip(*points))),len(s)-2);return nm(np.tanh(1.6*nm(bp(np.interp(p,np.arange(len(s)),s),60,6000))))
def flyby(d,peak,speed=.72):
    """the same CC0 engine driven past a microphone: 60 m/s, 7 m away at `peak` seconds. Pitch falls and the far car is dull and quiet, as in a real pass"""
    v,c=60.,343.;x=tt(d);q=(x-peak)*v*speed/.72;r=np.sqrt(q*q+49);f=1/(1+v*q/r/c);e=eng([(0,1.3*speed/.72),(d,1.3*speed/.72)],d+.2,8.)
    t=np.cumsum(f)/SR;t*=d/max(t[-1],d);y=np.interp(t,np.arange(len(e))/SR,e);near=np.clip(7/r,0,1);far=bp(y,70,1100)
    return nm((y*near+far*(1-near))*near**.75+.35*nm(bp(nz(d),250,3200))*near**1.6)
# ---------------------------------------------------------------- effects
def rain(d,hard=1.): x=tt(d);r=np.random.default_rng(12);y=nm(bp(nz(d),900,7500))*.7+.5*nm(bp(nz(d),150,800));y*=1+.12*np.sin(2*np.pi*.7*x);k=int(.018*SR);[y.__setitem__(slice(a:=int(q*SR),a+k),y[a:a+k]+.55*hard*np.sin(2*np.pi*r.uniform(1400,3800)*np.arange(k)/SR)[:len(y)-a]*np.exp(-np.arange(k)/SR*260)[:len(y)-a]) for q in r.uniform(0,max(.05,d-.03),int(d*26*hard))];return nm(y)
def tyres(d): x=tt(d);f=760+120*np.sin(2*np.pi*5.3*x)+90*np.sin(2*np.pi*11.7*x);p=2*np.pi*np.cumsum(f)/SR;return nm((np.sin(p)+.55*np.sin(2.02*p)+.35*np.sin(3.1*p))*(.75+.25*np.sin(2*np.pi*23*x))*.55+nm(bp(nz(d),500,3600)))
def hit(d=1.2):
    x=tt(d);y=1.3*np.sin(2*np.pi*(46*x+2.6*(1-np.exp(-x*26))))*np.exp(-x*7)+.9*nm(bp(nz(d),120,1900))*np.exp(-x*12)+.55*nm(bp(nz(d),1500,7000))*np.exp(-x*20);r=np.random.default_rng(5)
    for f,g,k in((318,.45,6),(527,.40,7),(811,.34,8),(1290,.28,10),(2130,.20,13)): y+=g*np.sin(2*np.pi*f*x+r.uniform(0,6))*np.exp(-x*k)
    for q in r.uniform(.05,.55,12): i=int(q*SR);k=int(.05*SR);y[i:i+k]+=.30*nm(bp(r.standard_normal(k),900,7000))*np.exp(-np.arange(k)/SR*80)
    return nm(y)
def creak(d): x=tt(d);f=np.interp(x,[0,d*.4,d*.7,d],[150,240,175,120])*(1+.05*np.sin(2*np.pi*7*x));p=2*np.pi*np.cumsum(f)/SR;s=(np.sin(p)>.2).astype(float);return nm(bp(s*(1+.4*nz(d)),260,3200))*np.minimum(1,x*6)*np.minimum(1,(d-x)*4)
def wobble(d=1.1): x=tt(d);f=92+26*np.sin(2*np.pi*5.2*x)*np.exp(-x*1.4);p=2*np.pi*np.cumsum(f)/SR;return nm(sum(np.sin(p*h+1.5*np.sin(2*np.pi*5.2*x))/h**.8 for h in(1,2,3,5,7))*np.exp(-x*2.6))+.35*nm(bp(nz(d),900,4200))*np.exp(-x*9)
def hammer(f=1): d=.34;x=tt(d);return nm(sum(g*np.sin(2*np.pi*q*f*x)*np.exp(-x*k) for q,g,k in((610,1,16),(1480,.7,20),(2650,.5,26),(4300,.3,36)))+.8*nm(bp(nz(d),900,6000))*np.exp(-x*70))
def scratch(d): x=tt(d);return nm(bp(nz(d),2400,8200)*(.35+.65*np.abs(np.sin(2*np.pi*3.1*x))))*np.minimum(1,x*40)*np.minimum(1,(d-x)*40)
def rattle(d):
    y=np.zeros(int(d*SR));r=np.random.default_rng(6);k=int(.05*SR);u=0.
    while u<d-.06: a=int(u*SR);y[a:a+k]+=r.uniform(.5,1)*nm(bp(r.standard_normal(k),350,4200))*np.exp(-np.arange(k)/SR*75);u+=.030+.012*r.random()
    return nm(y+.25*nm(bp(nz(d),150,900)))
def drip(d=.9): x=tt(d);f=620+900*x/.12*np.exp(-x*9);p=2*np.pi*np.cumsum(f)/SR;return nm(np.sin(p)*np.exp(-x*15)+.35*np.sin(1.5*p)*np.exp(-x*24)+.25*nm(bp(nz(d),2000,7000))*np.exp(-x*120))
def steps(n,gap=.30): y=np.zeros(int((n*gap+.4)*SR));[y.__setitem__(slice(a:=int(i*gap*SR),a+int(.16*SR)),nm(bp(nz(.16),180,2600)*np.exp(-tt(.16)*30))*(1-.10*i)) for i in range(n)];return y
click=lambda f=900,d=.09:nm(np.sin(2*np.pi*f*tt(d))*np.exp(-tt(d)*70)+.6*nm(bp(nz(d),1200,7000))*np.exp(-tt(d)*140))
def music():
    """E minor, 120 beats. Driving for the crash and the good morning, sour for the chief, building with the helpers, bare for the two secrets, dark in the rain, nothing under the drop and under "couldn't refuse"."""
    B=.5;y=np.zeros(int((T+3)*SR));hz=lambda m:440*2**((m-69)/12)
    def put(a,s,v):
        i=int(a*SR)
        if 0<=i<len(y): y[i:i+len(s)]+=v*s[:len(y)-i]
    def bass(m,d): x=tt(d);p=2*np.pi*hz(m)*x;return np.tanh(1.7*(np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p)))*np.minimum(1,x*150)*np.exp(-x*3.6)*np.minimum(1,(d-x)*50)
    def pluck(m,d=.5,b=1.1): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*h*x)*np.exp(-x*(6+5*h))/h**b for h in range(1,7))
    def pad(m,d): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*c*x)+.25*np.sin(4*np.pi*hz(m)*c*x) for c in(.996,1,1.005))/3*np.minimum(1,x*2.5)*np.minimum(1,(d-x)*2.5)
    x=tt(.35);kick=np.sin(2*np.pi*(46*x+2.3*(1-np.exp(-x*30))))*np.exp(-x*10);x=tt(.2);snap=nm(bp(nz(.2),1100,5000))*np.exp(-x*24);x=tt(.05);hat=nm(bp(nz(.05),6500,14000))*np.exp(-x*90)
    SEC=[(0,"drive"),(at("step"),"thin"),(at("hold"),"dark"),(at("rewind"),"bright"),(at("roof"),"thin"),(at("sheet")-.03,"none"),(at("chief"),"sour"),(at("lights"),"build"),(at("friday"),"pulse"),(at("back"),"none"),(at("back",.9),"float"),(at("notice"),"thin"),(at("notice",2.35),"none"),(at("row"),"dark"),(at("start"),"drive"),(at("eleventh"),"float"),(at("talk"),"none"),(at("turns"),"thin"),(at("looks"),"float"),(w("Thinking")-.05,"none"),(T+1,"none")]
    line=[64,67,None,71,69,67,64,None,62,64,67,None,69,67,62,59]
    for i in range(int(T/(B/2))+1):
        a=i*B/2;s=[k for q,k in SEC if q<=a+.01][-1];bar=(i//8)%4;root=[40,36,43,38][bar];ch=[[64,67,71],[60,64,67],[62,67,71],[62,66,69]][bar]
        if s=="none": continue
        if i%8==0:
            for m in ch: put(a,pad(m-(12 if s in("sour","dark") else 0),B*4.2),{"sour":.14,"dark":.13,"float":.15,"thin":.08,"bright":.10,"build":.10,"drive":.09,"pulse":.05}[s])
        if s in("drive","bright","build"):
            put(a,bass(root-12+(12 if i%4==3 else 0),B*.45),.55 if i%2==0 else .30);m=line[i%16]
            if m and s!="drive": put(a,pluck(m+12,.42),.28)
            if i%2==0: put(a,kick,.75 if s!="build" else .45)
            if i%4==2 and s!="build": put(a,snap,.30)
            put(a+B/4,hat,.12)
        elif s=="pulse":
            put(a,bass(root-12,B*.45),.45 if i%2==0 else .22)
        elif s=="thin":
            if i%4==0: put(a,bass(root-12,B*.9),.42)
            if i%8 in(3,6): put(a,pluck(ch[i%3]+12,.4),.18)
            put(a,hat,.06)
        elif s in("dark","sour"):
            if i%8==0: put(a,bass(root-12,B*1.8),.5)
            if i%8==4: put(a,pluck(ch[1]-1 if s=="sour" else ch[0],.8),.20)
            if s=="dark" and i%2==0: put(a,kick,.35)
        elif s=="float": put(a,pluck([76,71,67,71,74,69,66,67][i%8],.7,1.5),.19)
    e=np.ones(len(y));cut=[(q,SEC[i+1][0]) for i,(q,k) in enumerate(SEC[:-1]) if k=="none"]
    for a,b in cut: i,j=int(a*SR),min(len(y),int(b*SR));e[i:j]=0;k=int(.05*SR);e[i-k:i]=np.linspace(1,0,k)
    y*=e
    a=at("notice",2.35);d=at("row")-a;z=(np.sin(2*np.pi*hz(28)*tt(d))+.4*np.sin(2*np.pi*hz(40)*tt(d)+.6*np.sin(2*np.pi*.4*tt(d))))*np.minimum(1,tt(d)*3)*np.minimum(1,(d-tt(d))*3);put(a,z,.42)   # one low note for the first secret
    return nm(y[:int(T*SR)])
def sound():
    N=int(T*SR);v=np.zeros(N);s=np.zeros(N+4*SR);e=np.zeros(N+4*SR)
    for n,a,_ in LN: y=librosa.load(OUT/"voice"/f"{n}.wav",sr=SR)[0];i=int(a*SR);v[i:i+len(y)]+=y[:N-i]
    def put(t,y,g,b=s): i=max(0,int(t*SR));b[i:i+len(y)]+=g*y[:max(0,len(b)-i)]
    P=lambda n,d,g,k,l=.4: put(at(n,d),fx(k,l),g);en=lambda t,y,g,a=.03,b=.08: put(t,fade(y,a,b),g,e)
    for n,k,g in [("step","farm",.05),("rewind","farm",.05),("flash","farm",.04),("board","room",.06),("roof","farm",.05),("pencil","room",.06),("visit","night",.06),("chief","room",.08),("lights","night",.07),("join","shop",.06),("friday","shop",.06),("saturday","shop",.06),("satnight","shop",.06),("back","farm",.05),("notice","room",.05),("talk","room",.07),("turns","room",.06),("eleventh","farm",.04)]: put(at(n),fade(amb(k,dur(n)+.1)),g)
    HIT=.74                                            # 1: tyres slide, the rail, dust settling
    put(0,fade(tyres(HIT+.04),.004,.03),.62);en(0,eng([(0,1.05),(HIT,.80)],HIT+.10,8.),.42,.004,.08);put(HIT,hit(),1.35);put(HIT+.02,fx("clang",.9),.30);put(HIT+.35,fade(nm(bp(nz(1.5),300,2600)),.05,1.2),.16);put(HIT+.55,fx("clunk",.3),.20);put(1.72,fx("click",.1),.12);put(2.05,fx("clunk",.25),.14)
    put(at("step",.02),fx("thud",.3),.30);put(at("step",.42),steps(4,.31),.30)
    for q in(.42,.60,.78,.92): put(at("hold",q),fx("clunk",.25),.30)
    put(at("hold",1.22),creak(.75),.34);put(at("hold",1.40),hit(.7),.28)
    y=np.flip(hit(1.0));put(at("rewind",-.25),fade(y,.2,.01),.42);put(at("rewind",.0),np.flip(fx("whoosh",.6)),.30);P("rewind",.62,.26,"clunk",.25);put(at("rewind",.7),steps(3,.30),.12)
    d=dur("flash")+.12;en(at("flash",-.06),flyby(d,.72),.95,.05,.10);d=dur("flash");en(at("flash"),eng([(0,1.1),(.6,1.2),(.8,.95),(d,.9)],d,30.2)*np.interp(tt(d),[0,.55,.75,d],[.25,1,1,.35]),.45)
    for i,q in enumerate((.17,.28,.39)): put(at("board",q),click(700+80*i),.22)
    P("board",.62,.55,"clunk",.35);put(at("board",.62),click(1300),.34)
    d=dur("roof");put(at("roof"),fade(nm(bp(nz(d),120,900)),.04,.06),.16);P("roof",.18,.24,"clunk",.2);P("roof",.55,.22,"cloth",.3);P("roof",.72,.20,"clunk",.2)
    for a,d in((.05,.52),(.62,.28),(.95,.30),(1.30,.25),(1.60,.45),(2.10,.26)): put(at("pencil",a),scratch(d),.17)
    put(at("visit"),rattle(.55),.40);P("visit",.52,.40,"clunk",.3);put(at("visit",.05),steps(3,.27),.16)
    put(w("sheet")-.10,wobble(1.0),.46)                                  # everything else is silent here
    d=dur("chief");put(at("chief"),fade(nm(np.sin(2*np.pi*100*tt(d))+.4*np.sin(2*np.pi*200*tt(d))),.1,.2),.045)
    for q in(.10,.42): put(at("chief",q),hammer(.8),.20)
    put(at("chief",2.25),click(1500,.07),.26)
    for i,q in enumerate((.42,.62,.86,1.10)): put(at("lights",q),click(560+50*i),.34-.04*i);put(at("lights",q+.01),fx("clunk",.14),.16)
    put(at("lights",.55),steps(4,.29),.18);put(at("join",.45),steps(4,.27),.20)
    for q,g,f0 in((1.10,.26,1.3),(1.42,.22,1.6),(1.72,.22,1.1)): put(at("join",q),hammer(f0),g)
    a=at("friday");n=0;gap=.245
    while a<at("back")-.06: put(a,hammer([1,.86,1.12,.94][n%4]),.44 if n%2==0 else .26);(n%2==0) and put(a,fx("thud",.18),.18);a+=gap;gap=max(.085,gap*.955);n+=1
    put(at("back"),rattle(.50),.42);P("back",.48,.30,"clunk",.35);d=dur("back")-.45;put(at("back",.45),fade(nm(bp(nz(d),140,1100)*(1+.5*np.sin(2*np.pi*3.3*tt(d)))),.15,.3),.20);put(at("back",.6),steps(6,.30),.14)
    put(at("notice",.05),steps(2,.30),.20);P("notice",.52,.18,"cloth",.5);P("notice",1.05,.16,"cloth",.5);put(at("notice",1.95),steps(2,.27),.16)
    for y_,u,_ in years()[1:]: put(u,click(1050,.05),.17)
    put(years()[-1][1],fx("clunk",.3),.30)
    d=dur("row")+.05;put(at("row"),fade(rain(d,.8),.5,.05),.30);d=dur("row");en(at("row"),eng([(0,.55),(d,.50)],d,15.),.22,.3,.1);P("row",1.52,.50,"clunk",.35);put(at("row",1.52),click(1300),.30)
    d=dur("start")+dur("wander")+.05;put(at("start"),fade(rain(d,1.2),.02,.10),.42);d=dur("start")+.05;y=sum(np.roll(eng([(0,a*.8),(.15,a),(d,a*1.35)],d,q),i*700) for i,(a,q) in enumerate(((1.0,3.),(.86,5.5),(1.14,8.),(.94,30.3))));en(at("start"),nm(y),.80,.02,.10);put(at("start",.55),fx("whoosh",.5),.26)
    d=dur("wander");en(at("wander"),eng([(0,.95),(.45,1.18),(.9,.90),(1.35,1.22),(1.7,.98),(d,1.1)],d,3.),.62,.04,.06);put(at("wander"),fade(nm(bp(nz(d),200,1600)*(1+.5*np.sin(2*np.pi*2.1*tt(d)))),.05,.05),.20)
    d=dur("eleventh");en(at("eleventh"),flyby(d,1.72,.62),.95,.15,.4);en(at("eleventh"),eng([(0,.80),(1.6,.88),(1.9,.72),(d,.55)],d,9.5)*np.interp(tt(d),[0,1.0,1.65,2.0,d],[.12,.45,1,.55,.08]),.55)
    put(at("drop",.46),drip(),.85);d=at("turns")-at("drop",.95);put(at("drop",.95),fade(rain(d,.5),.8,.1),.16)
    d=at("visor",.72)-at("looks");put(at("looks"),fade(rain(d,.5)*np.interp(tt(d),[0,.4,d],[.5,1,.9]),.2,.02),.20);P("climb",.05,.26,"cloth",.3);P("climb",.40,.24,"clunk",.25);P("climb",.80,.34,"thud",.3)
    d=T-at("visor",.72);put(at("visor",.72),fade(tyres(d),.03,.002),.62);en(at("visor",.72),eng([(0,1.0),(d,1.05)],d,7.4),.42,.05,.002)
    a0,a1=int((w("It's",1)-.10)*SR),int((w("sheet")-.11)*SR)                # the promise collapses: nothing but the voice
    k=int(.03*SR)
    for b in(s,e): b[a0-k:a0]*=np.linspace(1,0,k);b[a0:a1]=0
    def rms(x): b=x[:len(x)//2400*2400].reshape(-1,2400);q=np.sqrt((b**2).mean(1));return np.sqrt((q[q>q.max()*.06]**2).mean())
    m=music();s=(s+.62*e)[:N];k=rms(s);R=rms(v);sf.write(OUT/"voice_only.wav",v/np.abs(v).max()*.9,SR);env=np.convolve(np.abs(v),np.ones(9600)/9600,"same")*1.25;duck=1-.45*np.clip(env/(.6*R),0,1)
    m*=.20*R/rms(m);s*=.32*R/k;cap=.60*np.abs(v).max();s=cap*np.tanh(s/cap);m*=duck;s*=1-.60*(1-duck)/.45
    print("music %.1f dB, effects %.1f dB against the voice"%(20*np.log10(rms(m)/R),20*np.log10(rms(s)/R)));mix=v+s+m;k=int(.004*SR);mix[-k:]*=np.linspace(1,0,k);sf.write(OUT/"raw.wav",mix/max(1,np.abs(mix).max()/.95),SR);sf.write(OUT/"effects_only.wav",s/np.abs(s).max()*.9,SR);sf.write(OUT/"music_only.wav",m/np.abs(m).max()*.9,SR)
    subprocess.run(["ffmpeg","-y","-v","error","-i",OUT/"raw.wav","-af",f"loudnorm=I=-14:TP=-1.5:LRA=9,volume={GAIN}dB,alimiter=limit=0.84:level=false","-ar",str(SR),"-t",f"{T:.4f}",OUT/"mix.wav"],check=True)
GAIN=2.4
def layers():
    """every sign as (picture, x, y, from, to), in the order they lie on the film"""
    L=[]
    for s,a,b,y,x,z in STAMPS: p=p2.stamp(s);im=Image.open(p);p=OUT/f"{p.stem}_{int(z*100)}.png";im.resize((int(im.width*z),int(im.height*z)),Image.LANCZOS).save(p);L.append((p,x,y,a,b))
    for q,a,b,y,rows,x in CARDS: p,c=p2.card(q,rows);L.append((p,c if x is None else x,y,a,b))
    p,c=pencil("ready",[("SPARE BODY:",84),("READY FOR ASSEMBLY",74)]);L.append((p,(1080-c)//2,942,at("pencil",.35),at("visit")))
    p,c=pencil("one",[("SPARE BODY:",78),("1 SHEET",120)],box=(246,240,222,250));L.append((p,(1080-c)//2,178,w("one")-.05,at("chief")))
    for y,a,b in years(): p,c=p2.card(f"y{y}",[(str(y),150,AM if y in(1976,2012) else WH)]);L.append((p,c,190,a,b))
    return [(p,x,y,round(a*FPS)/FPS,round(b*FPS)/FPS) for p,x,y,a,b in L]                       # on whole frames, or a changing sign blinks
cuts={c for k in K.values() for c in k}
def film(half):
    sz="540x960" if half else "1080x1920";args=[];flt=[];n=len(SH);XF=7
    for i,(k,c) in enumerate(SH): args+=["-i",shot(k,half)];flt.append(f"[{i}:v]trim=end_frame={c},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p[{'v' if k!='visor' else 'u'}{i}]")
    args+=["-i",OUT/"mix.wav","-loop","1","-framerate","30","-t","2","-i",H/"first.png"]                   # the last seven frames melt into the real first picture, so the loop has no jump
    c=SH[-1][1];flt.append(f"[{n+1}:v]scale=1080:1920,setsar=1,format=yuva420p,fade=in:st={(c-XF-1)/FPS:.4f}:d={XF/FPS:.4f}:alpha=1[ff];[u{n-1}][ff]overlay=0:0:shortest=1,trim=end_frame={c},format=yuv420p[v{n-1}]")
    flt.append("".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1[c0]");lay=layers();hard=lambda x:abs(x*FPS-round(x*FPS))<.01 and round(x*FPS) in cuts;ends={(l[0].name,round(l[4]*FPS)) for l in lay}
    for j,(p,x,y,a,b) in enumerate(lay):
        yr=p.name.startswith("card_y");L=b-a;hi=yr or hard(a) or (p.name,round(a*FPS)) in ends;ho=yr or hard(b) or any(abs(l[3]-b)<.01 for l in lay);e=2/FPS if hi else 0
        fx_=("" if hi else ",fade=in:st=0:d=0.1:alpha=1")+("" if ho else f",fade=out:st={L+e-.15:.3f}:d=0.15:alpha=1")
        args+=["-loop","1","-framerate","30","-t",f"{L+e+.1:.3f}","-i",p];flt.append(f"[{n+2+j}:v]format=rgba{fx_},setpts=PTS+{a-e}/TB[s{j}]");flt.append(f"[c{j}][s{j}]overlay=x={x}:y={y}:eof_action=pass:enable='between(t,{a-.01},{b-(.02 if ho and b<T else 0)})'[c{j+1}]")
    flt.append(f"[c{len(lay)}]subtitles={OUT/'subs.ass'}:fontsdir={p2.P1/'assets'},scale={sz.replace('x',':')},format=yuv420p[o]");out=OUT/("preview.mp4" if half else "kojima.mp4")
    subprocess.run(["ffmpeg","-y","-v","error",*map(str,args),"-filter_complex",";".join(flt),"-map","[o]","-map",f"{n}:a","-frames:v",str(TOTAL),"-c:v","libx264","-crf","17" if not half else "20","-preset","medium" if not half else "veryfast","-r",str(FPS),"-c:a","aac","-b:a","256k","-movflags","+faststart",str(out)],check=True);print(out,T)
def shot(k,half):
    d=OUT/"kojima"/("shots_preview" if half else "shots");q=[x for x in sorted(d.glob(f"*{k}.mp4")) if x.stem.split("_")[-1]==k];assert q,f"no picture for {k} in {d}";return q[0]
if __name__=="__main__":
    a=sys.argv[1:];p2.ass();p2.srt(OUT/"kojima.srt")
    if "cards" in a: print("\n".join(f"{p.name:34s} x{x} y{y} {Image.open(p).size} {u:.2f}-{q:.2f}" for p,x,y,u,q in layers()));sys.exit()
    if "film" not in a: sound()
    if "sound" not in a: film("half" in a)
