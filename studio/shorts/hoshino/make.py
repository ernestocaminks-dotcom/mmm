"""Cuts "Hoshino": python3 make.py [sound|cards|film] [half]   (needs out/voice/*.wav and the rendered shots)
Tools come from Nagata part 2 (../nagata2/make.py) and our Kojima film. The engine is one real CC0 recording (sound/CREDITS.md); rain, water, wiper, clock, chalk, crew and music are made here."""
import sys,json,subprocess,pathlib,importlib.util,numpy as np,soundfile as sf,librosa
H=pathlib.Path(__file__).resolve().parent;_s=importlib.util.spec_from_file_location("part2",H.parent/"nagata2/make.py");p2=importlib.util.module_from_spec(_s);_s.loader.exec_module(p2)
OUT=H/"out";SR,FPS=p2.SR,p2.FPS;fx,fade,bp,nm,nz,tt,amb=p2.fx,p2.fade,p2.bp,p2.nm,p2.nz,p2.tt,p2.amb;Image,ImageDraw=p2.Image,p2.ImageDraw
SH=[(l.split()[0],round(float(l.split()[1])*FPS)) for l in open(H/"hoshino_timing.txt") if l.strip() and l[0]!="#"];K={};f=0
for n,c in SH: K[n]=(f,f+c);f+=c
TOTAL=f;T=TOTAL/FPS;at=lambda n,d=0.:K[n][0]/FPS+d;dur=lambda n:(K[n][1]-K[n][0])/FPS
LEAD=.03;W=[];LN=[];t=LEAD
for l in json.load(open(H/"voice/words.json")): LN.append((l["shot"],t,l["len"]));W+=[(t+a,x,t+l["len"]) for a,x in l["words"]];t+=l["len"]+l["gap"]
KEEP={"Japanese","European","Porsches"}
SP=[("this race.","this RACE",0),("He's angry,","He's ANGRY",1),("the fastest man","the FASTEST man",0),("undriveable.","UNDRIVEABLE",1),("about three hours.","about THREE HOURS",1),("Race, or","RACE, or",1),("cancel?","CANCEL?",1),("race, but","RACE, but",1),("shorter.","SHORTER",1),("no.","NO",1),("one by one,","ONE BY ONE",1),("into the pits.","into the PITS",0),("rain tyres","rain tyres",0),("float on","FLOAT on",1),("the water.","the water",0),("three serious","THREE SERIOUS",1),("accidents","ACCIDENTS",1),("pull in too.","pull in too",0),("white car","WHITE car",0),("doesn't.","DOESN'T",1),("deep-grooved tyres","DEEP-GROOVED tyres",1),("cope better.","cope better",0),("started third.","started THIRD",1),("already left.","ALREADY LEFT",1),("leads.","LEADS",1),("Two teammates","TWO teammates",0),("to drive too.","to drive too",0),("never drive.","NEVER drive",1),("Why?","WHY?",1),("in anger.","in ANGER",1),("knew the","KNEW the",1),("of the track.","of the track",0),("two hours,","TWO HOURS",1),("by a lap.","by A LAP",1),("the first","the FIRST",1),("Japanese driver","Japanese driver",0),("on four wheels.","on FOUR WHEELS",1),("still angry,","still ANGRY",1),("decided sooner,","decided SOONER",1),("race, or","RACE, or",1),("cancel.","CANCEL",1),("how tense","how TENSE",1),("a race.","a race",0),("Eighty-three thousand","EIGHTY-THREE THOUSAND",1),("people are","people are",0),("organisers say.","organisers say",0),("Your call:","YOUR CALL",1)]
for k,v in dict(OUT=OUT,SH=SH,K=K,TOTAL=TOTAL,T=T,W=W,LN=LN,KEEP=KEEP,SP=SP).items(): setattr(p2,k,v)
p2.at=at;p2.dur=dur;p2.col=lambda s:p2.GRN if s.startswith("REPORTED") or s=="ON RECORD" else p2.ORG if s=="ACCOUNTS DIFFER" else (232,236,246)
_card=p2.card
def card(q,rows): return _card(q,[None if r is None else (r[0],int(min(r[1],r[1]*890/p2.fnt(r[1]).getlength(r[0]))),r[2]) for r in rows])
p2.card=card
w=lambda s,k=0:[a for a,x,_ in W if x.startswith(s)][k]
# ---------------------------------------------------------------- stamps and signs, word for word from the locked script
WH,AM,SF,RED=p2.WH,p2.AM,p2.SF,p2.RED;RE,RP,OR,MS="REENACTMENT","REPORTED","ON RECORD","REPORTED: MOTOR SPORT, 1985"
both=lambda s,a,b:[(s,a,b,48,20,.86),(RE,a,b,48,575,.86)]; one=lambda s,a,b:[(s,a,b,48,575 if s==RE else 20,.86)]; two=lambda s,a,b:[(s,a,b,48,20,.86),(RE,a,b,128,575,.86)]
STAMPS=[*both(RP,0,at("spin")),*two(MS,at("spin"),at("clock")),*one(RE,at("clock"),at("boxes")),*one(OR,at("boxes"),at("pace")),*both(OR,at("pace"),at("float")),*one(RE,at("float"),at("accidents")),*two(MS,at("accidents"),at("pull")),*both(OR,at("pull"),at("grooves")),*one(RE,at("grooves"),at("order")),*one(OR,at("order"),at("mates")),*both(OR,at("mates"),at("eyes")),*both(RP,at("eyes"),at("flag")),("ACCOUNTS DIFFER",at("eyes"),at("flag"),118,20,.80),*one(OR,at("flag"),at("out")),*one(RE,at("out"),at("press")),*both(RP,at("press"),at("chalk")),("OUR TRANSLATION",at("press"),at("chalk"),118,20,.80),*one(RE,at("chalk"),T)]
TWO,NV,AN,WN=w("Both")-.06,w("never")-.06,w("anger")-.62,w("wins",1)-.05
CARDS=[("winner",0,at("angry"),205,[("THE WINNER",112,AM)],None),("angry",at("angry"),at("spin"),205,[("ANGRY",120,RED)],None),("where",at("spin"),at("clock"),250,[("FUJI, JAPAN.",84,AM),("6 OCTOBER 1985",64,WH)],None),
("three",w("about")-.06,w("Race,")-.06,205,[("ABOUT 3 HOURS",100,AM)],None),("shorter",w("shorter")-.05,at("pace"),372,[("SHORTER",84,AM)],None),
("track",at("fork"),at("float"),470,[("TRACK",62,WH)],150),("pits",at("fork"),at("float"),470,[("PITS",62,AM)],762),
("tyre",at("float"),at("accidents"),262,[("TYRE",54,WH)],60),("water",at("float"),at("accidents"),962,[("WATER",54,(140,225,240))],770),("road",at("float"),at("accidents"),1420,[("ROAD",54,SF)],60),
("acc1",w("three",1)-.06,w("recent")-.06,255,[("3 SERIOUS ACCIDENTS",82,AM)],None),("acc2",w("recent")-.06,at("pull"),255,[("3 SERIOUS ACCIDENTS",82,AM),("RECENT RACES",66,WH)],None),
("some",at("pull"),w("doesn't")-.45,205,[("SOME JAPANESE",84,WH),("CARS TOO",84,WH)],None),("deep",at("grooves"),at("order"),205,[("DEEP GROOVES",100,AM)],None),
("left",TWO,w("leads")-.25,205,[("1 AND 2:",56,SF),("LEFT ON LAP 1",88,WH)],None),
("mates",at("mates"),at("eyes"),205,[("HIS 2 TEAMMATES",88,WH)],None),("laps",NV,at("eyes"),1036,[("DROVE: 0 LAPS",74,AM)],None),
("anger",AN,at("map"),258,[("ANGER?",120,AM)],None),("knew",at("map"),at("flag"),258,[("KNEW THE TRACK?",92,AM)],None),("bylap",WN,at("out"),205,[("WINS BY 1 LAP",100,AM)],None),
("first1",w("first")-.06,w("world")-.06,205,[("FIRST JAPANESE WINNER",80,AM)],None),("first2",w("world")-.06,at("press"),205,[("FIRST JAPANESE WINNER",74,AM),("WORLD CHAMPIONSHIP RACE",56,WH),("ON 4 WHEELS",56,WH)],None),
("name",at("press"),w("It",1)-.06,258,[("KAZUYOSHI HOSHINO",84,WH)],None),("soon1",w("It",1)-.06,w("race,",1)-.06,258,[("DECIDE SOONER:",88,AM)],None),("soon2",w("race,",1)-.06,w("And")-.04,258,[("DECIDE SOONER:",70,AM),("RACE, OR CANCEL",80,WH)],None),
("tense",w("And")-.04,at("chalk"),258,[("UNDERSTAND HOW",66,WH),("TENSE DRIVERS ARE",78,AM)],None),("count",at("chalk",.45),at("crowd"),205,[("ORGANISERS\u2019 COUNT",82,WH)],None)]
def duo(name,left,right,lit=0):
    """two signs side by side; lit: 0 neither, 1 the left one"""
    im=Image.new("RGBA",(1000,150),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,s in enumerate((left,right)):
        on=lit==i+1;x=i*510;d.rounded_rectangle((x+4,4,x+486,146),26,fill=(255,186,62,245) if on else (22,24,36,220),outline=(255,226,150,255) if on else (128,136,152,255),width=6);f=p2.fnt(84);d.text((x+245,76),s,font=f,fill=(22,20,30,255) if on else (176,184,200,255),anchor="mm")
    p=OUT/f"card_{name}.png";im.save(p);return p
def climb():
    """3RD, an arrow, 1ST: the arrow is drawn, the typeface has none"""
    R=[]
    for n,(a,b,c1,c2) in {"c3":("3RD","",WH,WH),"c31":("3RD","1ST",SF,AM)}.items():
        f=p2.fnt(104);wa=f.getlength(a);wb=f.getlength(b) if b else 0;W0=int(wa+92+(wb+150 if b else 0));im=Image.new("RGBA",(W0,172),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,W0-1,171),30,fill=(14,14,28,205));d.text((46,86),a,font=f,fill=c1+(255,),anchor="lm")
        if b: x=46+wa+26;d.rectangle((x,79,x+66,93),fill=WH+(255,));d.polygon([(x+60,58),(x+100,86),(x+60,114)],fill=WH+(255,));d.text((W0-46,86),b,font=f,fill=c2+(255,),anchor="rm")
        p=OUT/f"card_{n}.png";im.save(p);R.append((p,(1080-W0)//2))
    return R
# ---------------------------------------------------------------- the engine: one real CC0 recording, cut, played slower or faster and filtered. Not his car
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
def slap():
    d=.9;x=tt(d);return nm(1.1*nm(bp(nz(d),250,5200))*np.exp(-x*9)+.8*np.sin(2*np.pi*(62*x+2*(1-np.exp(-x*30))))*np.exp(-x*12)+.5*nm(bp(nz(d),1800,9000))*np.exp(-x*5)*np.minimum(1,x*30))
def hiss(d): x=tt(d);return nm(bp(nz(d),1400,8500)*(.75+.25*np.sin(2*np.pi*6.1*x))+.5*nm(bp(nz(d),300,1400)))
def tick(f=1): d=.10;x=tt(d);return nm(np.sin(2*np.pi*2100*f*x)*np.exp(-x*95)+.6*np.sin(2*np.pi*760*f*x)*np.exp(-x*60)+.5*nm(bp(nz(d),1800,8000))*np.exp(-x*190))
def wiper(d=.55): x=tt(d);return nm(bp(nz(d),420,2600)*np.sin(np.pi*x/d)**1.4+.16*np.sin(2*np.pi*(310*x+70*x*x/d))*np.sin(np.pi*x/d)**2)
def hollow(d): x=tt(d);f=np.interp(x,[0,d*.35,d],[120,176,205]);p=2*np.pi*np.cumsum(f)/SR;return nm(np.sin(p)+.5*np.sin(2*p)+.5*nm(bp(nz(d),300,900)))
def crew(d):
    """a few voices without words: hummed vowels from filtered pulses"""
    x=tt(d);y=np.zeros(len(x));r=np.random.default_rng(21)
    for k in range(9):
        a=r.uniform(0,max(.1,d-.5));l=r.uniform(.18,.42);z=tt(l);f0=r.uniform(105,190);p=2*np.pi*np.cumsum(f0*(1+.10*np.sin(2*np.pi*3*z+k)))/SR;s=np.sign(np.sin(p))*.5+np.sin(p);v=nm(bp(s+.05*nz(l)[:len(s)],350+90*(k%4),1000+230*(k%3)))*np.sin(np.pi*z/l)**.8;i=int(a*SR);m=min(len(v),len(y)-i);y[i:i+m]+=v[:m]*r.uniform(.5,1)
    return nm(y)
def chalk(d): x=tt(d);return nm(bp(nz(d),2200,7600)*(.4+.6*np.abs(np.sin(2*np.pi*4.6*x)))+.12*np.sin(2*np.pi*2900*x))*np.minimum(1,x*50)*np.minimum(1,(d-x)*50)
def brolly(d): y=nm(bp(nz(d),300,3800));r=np.random.default_rng(3);k=int(.03*SR);[y.__setitem__(slice(a:=int(q*SR),a+k),y[a:a+k]+.7*np.sin(2*np.pi*r.uniform(260,620)*np.arange(k)/SR)[:len(y)-a]*np.exp(-np.arange(k)/SR*150)[:len(y)-a]) for q in r.uniform(0,max(.05,d-.04),int(d*60))];return nm(y)
def music():
    """D minor, 92 beats in six-eight: a low bowed note, wooden mallets and one tom. Nothing under the wait, under his words or under the last question."""
    E=60/92/3*2;y=np.zeros(int((T+3)*SR));hz=lambda m:440*2**((m-69)/12)
    def put(a,s,v):
        i=int(a*SR)
        if 0<=i<len(y): y[i:i+len(s)]+=v*s[:len(y)-i]
    def bow(m,d): x=tt(d);p=2*np.pi*hz(m)*x+.10*np.sin(2*np.pi*4.6*x);return sum(np.sin(p*h)/h**1.25 for h in range(1,8))*np.minimum(1,x*3)*np.minimum(1,(d-x)*3.5)
    def wood(m,d=.42): x=tt(d);f=hz(m);return np.sin(2*np.pi*f*x)*np.exp(-x*9)+.45*np.sin(2*np.pi*3.93*f*x)*np.exp(-x*26)+.10*nm(bp(nz(d),900,4000))*np.exp(-x*120)
    def reed(m,d): x=tt(d);p=2*np.pi*hz(m)*x;return (np.sin(p)+.33*np.sin(3*p)+.18*np.sin(5*p))*np.minimum(1,x*6)*np.minimum(1,(d-x)*5)
    x=tt(.5);tom=np.sin(2*np.pi*(72*x+1.5*(1-np.exp(-x*22))))*np.exp(-x*7);x=tt(.09);shk=nm(bp(nz(.09),4200,11000))*np.exp(-x*42)
    SEC=[(0,"ride"),(at("angry"),"low"),(at("spin"),"ride"),(at("shake"),"low"),(at("clock")-.03,"none"),(at("boxes",.86),"ride"),(at("fork"),"low"),(at("float"),"turn"),(at("accidents"),"low"),(at("pull"),"ride"),(at("order"),"turn"),(at("leads"),"ride"),(at("mates"),"low"),(at("eyes"),"turn"),(at("map"),"wide"),(at("flag"),"ride"),(at("out"),"wide"),(at("press"),"low"),(w("It",1)-.10,"none"),(at("chalk"),"wide"),(w("Your")-.08,"none"),(T+1,"none")]
    ROOT=[38,34,41,36];CH=[[62,65,69],[58,62,65],[60,65,69],[60,64,67]]
    for i in range(int(T/E)+1):
        a=i*E;s=[k for q,k in SEC if q<=a+.01][-1];bar=(i//12)%4;r=ROOT[bar];c=CH[bar];j=i%12
        if s=="none": continue
        if j==0: put(a,bow(r,E*12.3),{"ride":.17,"low":.24,"turn":.18,"wide":.20}[s])
        if s=="ride":
            if j in(0,3,6,9): put(a,tom,.55 if j in(0,6) else .28)
            put(a,shk,.10 if j%3 else .18)
            if j in(0,2,3,5,8,9,11): put(a,wood(c[(j*2+i//12)%3]+12),.22)
        elif s=="low":
            if j in(0,7): put(a,wood(c[j%3],.7),.18)
            if j==0: put(a,tom,.30)
        elif s=="turn":
            put(a,wood(c[[0,1,2,1][i%4]]+12),.17)
            if j%6==0: put(a,tom,.40)
        elif s=="wide":
            if j in(0,6): put(a,reed(c[2 if j==0 else 1]+12,E*6),.07);put(a,reed(c[0]+12,E*6),.05)
            if j%3==0: put(a,wood(c[(j//3)%3]+12,.6),.15)
    e=np.ones(len(y));cut=[(q,SEC[i+1][0]) for i,(q,k) in enumerate(SEC[:-1]) if k=="none"]
    for a,b in cut: i,j=int(a*SR),min(len(y),int(b*SR));e[i:j]=0;k=int(.06*SR);e[max(0,i-k):i]=np.linspace(1,0,min(k,i))
    return nm((y*e)[:int(T*SR)])
def sound():
    N=int(T*SR);v=np.zeros(N);s=np.zeros(N+4*SR);e=np.zeros(N+4*SR)
    for n,a,_ in LN: y=librosa.load(OUT/"voice"/f"{n}.wav",sr=SR)[0];i=int(a*SR);v[i:i+len(y)]+=y[:N-i]
    def put(t,y,g,b=s): i=max(0,int(t*SR));y=y[max(0,-int(t*SR)):];b[i:i+len(y)]+=g*y[:max(0,len(b)-i)]
    P=lambda n,d,g,k,l=.4: put(at(n,d),fx(k,l),g);en=lambda t,y,g,a=.03,b=.08: put(t,fade(y,a,b),g,e);R=lambda n,g,h=1.,a=.05,b=.05: put(at(n),fade(rain(dur(n)+.05,h),a,b),g)
    # 1, 2: engine, slap of water, quiet room
    en(0,flyby(1.25,.80),1.0,.002,.20);put(0,fade(hiss(.95),.002,.1)*np.interp(tt(.95),[0,.7,.95],[.35,1,.6]),.30);put(.78,slap(),1.25);put(at("angry"),fade(amb("room",dur("angry")),.15,.1),.09);put(at("angry",.10),drip(.5),.16);put(at("angry",1.95),fx("cloth",.35),.08)
    # 3, 4: tyres hiss round and round, then rain only
    d=1.55;x=tt(d);put(at("spin",-.05),fade(hiss(d)*(.55+.45*np.sin(2*np.pi*np.cumsum(np.interp(x,[0,d],[2.3,.5]))/SR))*np.interp(x,[0,1.1,d],[1,.6,0]),.04,.3),.62);en(at("spin"),eng([(0,1.15),(.5,.70),(1.2,.45),(1.5,.40)],1.5,8.),.34,.03,.3);put(at("spin",1.35),fx("clunk",.3),.18);R("shake",.34,1.);put(at("shake",.06),fx("cloth",.4),.08);put(at("shake",1.35),fx("cloth",.3),.07)
    # 5, 6: ticks under the jumps, rain growing. No music
    d=dur("clock")+dur("puddle");put(at("clock"),fade(rain(d+.05,1.3)*np.linspace(.45,1,int((d+.05)*SR)),.03,.05),.42)
    for i in range(int(d/.33)): put(at("clock",.09+.33*i),tick(1 if i%2==0 else .89),.50)
    # 7: boxes run past, one hard click, engines wake
    for i in range(14): put(at("boxes",.04+.06*i),click(820+18*(i%5),.05),.10)
    put(w("race,",0)-.03,click(1250),.30);put(at("boxes",1.36),fx("clunk",.4),.80);put(at("boxes",1.36),click(1500),.42);d=dur("boxes")-1.42;en(at("boxes",1.42),eng([(0,.35),(.35,.62),(d+.1,.58)],d+.1,1.),.42,.10,.06)
    for i in range(6): put(at("boxes",1.64+.05*i),fx("card",.12),.12)
    # 8, 9: engines held low; each car that turns in goes quiet
    d=dur("pace");en(at("pace"),nm(sum(np.roll(eng([(0,q),(d,q*1.05)],d,a),i*900) for i,(q,a) in enumerate(((.50,15.),(.42,9.5),(.58,3.))))),.40,.06,.08);put(at("pace"),fade(hiss(d),.1,.1),.20);R("pace",.16)
    d=dur("fork")+.3;x=tt(d);en(at("fork"),nm(sum(eng([(0,q),(d,q*.9)],d,a)*np.interp(x,[0,c,c+.35,d],[1,1,0,0]) for q,a,c in((.62,3.,.25),(.55,8.,.75),(.68,9.5,1.25)))+.35*eng([(0,.5),(d,.5)],d,15.)),.46,.05,.25);put(at("fork"),fade(hiss(d),.05,.2),.16);R("fork",.16)
    for c in(.35,.85,1.35): put(at("fork",c),click(700),.16)
    # 10: the tyre note lifts and goes hollow
    d=dur("float");x=tt(d);put(at("float"),fade(hiss(d)*np.interp(x,[0,.35,.8,d],[1,.9,.25,.2]),.02,.06),.46);put(at("float",.15),fade(hollow(d-.15),.3,.1),.20);en(at("float"),eng([(0,.75),(.4,.85),(d,1.25)],d,8.)*np.interp(x,[0,.5,d],[.9,.6,.45]),.26,.02,.06)
    put(at("accidents"),fade(amb("room",dur("accidents")),.1,.1),.10);put(at("accidents"),fade(bp(rain(dur("accidents"),.6),200,1500),.1,.1),.10);P("accidents",2.0,.08,"cloth",.4);P("accidents",3.0,.08,"clunk",.15)
    # 12-14: two engines cut, one climbs; water torn away
    d=dur("pull");x=tt(d);en(at("pull"),nm(eng([(0,.60),(d,.50)],d,3.)*np.interp(x,[0,.55,.9,d],[1,1,0,0])+eng([(0,.52),(d,.46)],d,9.5)*np.interp(x,[0,1.0,1.4,d],[1,1,0,0])),.40,.04,.05);en(at("pull",1.05),eng([(0,.62),(.6,.85),(d-1.05,1.25)],d-1.0,8.)*np.interp(tt(d-1.0),[0,.7,d-1],[.1,1,.8]),.80,.1,.06);R("pull",.20);put(at("pull",1.75),slap()[:int(.7*SR)],.35)
    d=dur("grooves");x=tt(d);put(at("grooves"),fade(hiss(d)*(1-.55*np.exp(-((x-.86)/.13)**2)),.02,.05),.58);put(at("grooves",.70),fade(hollow(.34),.1,.1),.14);put(at("grooves",.99),fx("thud",.25),.34);en(at("grooves"),eng([(0,.95),(d,1.1)],d,8.),.32,.03,.05)
    # 15-17: two clicks, his engine, then many
    R("order",.16);put(at("order",1.30),click(1100),.44);put(at("order",1.62),click(980),.44);d=dur("order")-1.9+.05;en(at("order",1.90),eng([(0,.45),(d,.85)],d,1.5),.46,.10,.04);d=dur("leads")+dur("others");en(at("leads"),flyby(d+.3,.73+.12,.66),.95,.05,.25);put(at("leads"),fade(hiss(d),.05,.1),.26);d=dur("others");en(at("others",.25),nm(sum(np.roll(eng([(0,a),(d,a*1.1)],d,q),i*700) for i,(a,q) in enumerate(((.72,3.),(.60,5.5),(.82,8.),(.66,30.3))))),.40,.25,.08)
    # 18: one engine, three times
    R("mates",.20,.8)
    for i,p in enumerate((.38,1.18,2.02)): en(at("mates",p-.38),flyby(.80,.38,.70),(.34,.50,.44)[i],.04,.14)
    # 19, 20: wiper beat, then wind and rain from high up
    R("eyes",.24);d=dur("eyes");en(at("eyes"),bp(eng([(0,.85),(d,.95)],d,8.),60,1100),.30,.05,.08);[put(at("eyes",.05+.757*i),wiper(),.34) for i in range(4)];d=dur("map")+.05;put(at("map"),fade(nm(bp(nz(d),110,900)*(1+.5*np.sin(2*np.pi*.9*tt(d)))),.1,.1),.28);R("map",.13,.6);en(at("map"),bp(eng([(0,.9),(d,1.0)],d,8.),60,900)*np.interp(tt(d),[0,.9,d],[1,.15,.1]),.34,.03,.08)
    # 21, 22: it passes, it stops; crew without words
    d=dur("flag")+.15;en(at("flag"),flyby(d,1.0,.70),1.0,.06,.25);R("flag",.18);put(at("flag",.95),slap()[:int(.6*SR)],.30);d=.9;en(at("out"),eng([(0,.42),(.45,.38),(.75,.18),(d,.1)],d,15.)*np.interp(tt(d),[0,.5,d],[1,.8,0]),.26,.03,.2);R("out",.26);d=dur("out")-.4;put(at("out",.35),fade(crew(d),.3,.3),.15);put(at("out",.62),fx("clunk",.2),.16);put(at("out",2.02),fx("cloth",.45),.20);put(at("out",.25),fx("cloth",.4),.12)
    # 23: room tone; the tick returns and stops dead on "sooner"
    put(at("press"),fade(amb("room",dur("press")),.1,.1),.09);P("press",2.2,.06,"cloth",.5)
    for i in range(5): put(at("press",3.66+.16*i),tick(1 if i%2==0 else .89),.50)
    put(at("press",4.32),fx("clunk",.3),.46)
    # 24: chalk, umbrellas, one engine coming: the cut is the first slap of water
    for a,d in((.10,.20),(.34,.16),(.54,.10),(.68,.22),(.94,.20)): put(at("chalk",a),chalk(d),.20)
    put(at("chalk"),fade(amb("room",dur("chalk")),.05,.3),.08);put(at("chalk",1.9),fade(brolly(T-at("chalk",1.9)),.5,.002),.40);d=T-at("crowd");en(at("crowd"),bp(eng([(0,1.3),(d,1.3)],d,7.),60,2600)*np.interp(tt(d),[0,.6,d],[.03,.12,1]),.62,.05,.002);put(at("crowd",.6),fade(hiss(d-.6)*np.linspace(.05,1,int((d-.6)*SR)),.05,.002),.20)
    def rms(x): b=x[:len(x)//2400*2400].reshape(-1,2400);q=np.sqrt((b**2).mean(1));return np.sqrt((q[q>q.max()*.06]**2).mean())
    tw=np.arange(N)/SR-at("mates");v=v*(1+.7*np.clip(np.minimum((tw+.05)/.04,(.20-tw)/.06),0,1))  # the short word Two, lifted
    m=music();s=(s+.62*e)[:N];k=rms(s);R0=rms(v);sf.write(OUT/"voice_only.wav",v/np.abs(v).max()*.9,SR);env=np.convolve(np.abs(v),np.ones(9600)/9600,"same")*1.25;duck=1-.45*np.clip(env/(.6*R0),0,1)
    m*=.17*R0/rms(m);s*=.32*R0/k;cap=.60*np.abs(v).max();s=cap*np.tanh(s/cap);m*=duck;s*=1-.60*(1-duck)/.45;tm=np.arange(N)/SR-at("mates");s*=1-.8*np.clip(np.minimum((tm+.16)/.12,(.45-tm)/.15),0,1)
    print("music %.1f dB, effects %.1f dB against the voice"%(20*np.log10(rms(m)/R0),20*np.log10(rms(s)/R0)));mix=v+s+m;k=int(.003*SR);mix[-k:]*=np.linspace(1,0,k);sf.write(OUT/"raw.wav",mix/max(1,np.abs(mix).max()/.95),SR);sf.write(OUT/"effects_only.wav",s/np.abs(s).max()*.9,SR);sf.write(OUT/"music_only.wav",m/np.abs(m).max()*.9,SR)
    subprocess.run(["ffmpeg","-y","-v","error","-i",OUT/"raw.wav","-af",f"loudnorm=I=-14:TP=-1.5:LRA=9,volume={GAIN}dB,alimiter=limit=0.84:level=false","-ar",str(SR),"-t",f"{T:.4f}",OUT/"mix.wav"],check=True)
GAIN=2.4
def layers():
    """every sign as (picture, x, y, from, to), in the order they lie on the film"""
    L=[]
    for s,a,b,y,x,z in STAMPS: p=p2.stamp(s);im=Image.open(p);p=OUT/f"{p.stem}_{int(z*100)}.png";im.resize((int(im.width*z),int(im.height*z)),Image.LANCZOS).save(p);L.append((p,x,y,a,b))
    for q,a,b,y,rows,x in CARDS: p,c=p2.card(q,rows);L.append((p,c if x is None else x,y,a,b))
    L+=[(duo("duo","RACE?","CANCEL?"),40,205,w("Race,")-.06,w("race,",0)-.05),(duo("lit","RACE","CANCEL",1),40,205,w("race,",0)-.05,at("pace")),(duo("duo2","RACE?","CANCEL?"),40,205,at("crowd"),T)]
    (p,x),(q,z)=climb();L+=[(p,x,205,at("order"),TWO),(q,z,205,w("leads")-.25,at("others"))]
    return [(p,x,y,round(a*FPS)/FPS,round(b*FPS)/FPS) for p,x,y,a,b in L]                       # on whole frames, or a changing sign blinks
cuts={c for k in K.values() for c in k}
def film(half):
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(shot("finish",half)),"-frames:v","1",str(OUT/"first.png")],check=True)
    sz="540x960" if half else "1080x1920";args=[];flt=[];n=len(SH);XF=5
    for i,(k,c) in enumerate(SH): args+=["-i",shot(k,half)];flt.append(f"[{i}:v]trim=end_frame={c},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p[{'v' if k!='crowd' else 'u'}{i}]")
    args+=["-i",OUT/"mix.wav","-loop","1","-framerate","30","-t","4","-i",OUT/"first.png"]                   # the last seven frames melt into the real first picture, so the loop has no jump
    c=SH[-1][1];flt.append(f"[{n+1}:v]scale=1080:1920,setsar=1,format=yuva420p,fade=in:st={(c-XF-1)/FPS:.4f}:d={XF/FPS:.4f}:alpha=1[ff];[u{n-1}][ff]overlay=0:0:shortest=1,trim=end_frame={c},format=yuv420p[v{n-1}]")
    flt.append("".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1[c0]");lay=layers();hard=lambda x:abs(x*FPS-round(x*FPS))<.01 and round(x*FPS) in cuts;ends={(l[0].name,round(l[4]*FPS)) for l in lay}
    for j,(p,x,y,a,b) in enumerate(lay):
        yr=False;L=b-a;hi=yr or hard(a) or (p.name,round(a*FPS)) in ends;ho=yr or hard(b) or any(abs(l[3]-b)<.01 for l in lay);e=2/FPS if hi else 0
        fx_=("" if hi else ",fade=in:st=0:d=0.1:alpha=1")+("" if ho else f",fade=out:st={L+e-.15:.3f}:d=0.15:alpha=1")
        args+=["-loop","1","-framerate","30","-t",f"{L+e+.1:.3f}","-i",p];flt.append(f"[{n+2+j}:v]format=rgba{fx_},setpts=PTS+{a-e}/TB[s{j}]");flt.append(f"[c{j}][s{j}]overlay=x={x}:y={y}:eof_action=pass:enable='between(t,{a-.01},{b-(.02 if ho and b<T else 0)})'[c{j+1}]")
    flt.append(f"[c{len(lay)}]subtitles={OUT/'subs.ass'}:fontsdir={p2.P1/'assets'},scale={sz.replace('x',':')},format=yuv420p[o]");out=OUT/("preview.mp4" if half else "hoshino.mp4")
    subprocess.run(["ffmpeg","-y","-v","error",*map(str,args),"-filter_complex",";".join(flt),"-map","[o]","-map",f"{n}:a","-frames:v",str(TOTAL),"-c:v","libx264","-crf","17" if not half else "20","-preset","medium" if not half else "veryfast","-r",str(FPS),"-c:a","aac","-b:a","256k","-movflags","+faststart",str(out)],check=True);print(out,T)
def shot(k,half):
    d=OUT/"hoshino"/("shots_preview" if half else "shots");q=[x for x in sorted(d.glob(f"*{k}.mp4")) if x.stem.split("_")[-1]==k];assert q,f"no picture for {k} in {d}";return q[0]
if __name__=="__main__":
    a=sys.argv[1:];p2.ass();p2.srt(OUT/"hoshino.srt")
    if "cards" in a: print("\n".join(f"{p.name:34s} x{x} y{y} {Image.open(p).size} {u:.2f}-{q:.2f}" for p,x,y,u,q in layers()));sys.exit()
    if "film" not in a: sound()
    if "sound" not in a: film("half" in a)
