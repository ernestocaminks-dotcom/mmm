"""Cuts "This man drops his own car into a ditch": python3 make.py [sound|cards|half]   (needs out/voice/*.wav and the rendered shots)
Tools come from Nagata part 2 (../nagata2/make.py): captions, stamps, cards. New here: a two-stroke made from a real Trabant recording (CC0), rope, mud, projector, cicada, our own music."""
import sys,json,subprocess,pathlib,importlib.util,numpy as np,soundfile as sf,librosa
H=pathlib.Path(__file__).resolve().parent;_s=importlib.util.spec_from_file_location("part2",H.parent/"nagata2/make.py");p2=importlib.util.module_from_spec(_s);_s.loader.exec_module(p2)
OUT=H/"out";SR,FPS=p2.SR,p2.FPS;fx,fade,bp,nm,nz,tt,amb=p2.fx,p2.fade,p2.bp,p2.nm,p2.nz,p2.tt,p2.amb
SH=[(l.split()[0],round(float(l.split()[1])*FPS)) for l in open(H/"jimny_timing.txt") if l.strip() and l[0]!="#"];K={};f=0
for n,c in SH: K[n]=(f,f+c);f+=c
TOTAL=f;T=TOTAL/FPS;at=lambda n,d=0.:K[n][0]/FPS+d;dur=lambda n:(K[n][1]-K[n][0])/FPS
LEAD=.03;W=[];LN=[];t=LEAD
for l in json.load(open(H/"voice/words.json")): LN.append((l["shot"],t,l["len"]));W+=[(t+a,x,t+l["len"]) for a,x in l["words"]];t+=l["len"]+l["gap"]
KEEP={"Suzuki","Sadayoshi","Ono's","Hope","Osamu","America","Mount","Fuji","Japan","Jimny","American","Mitsubishi"}
SP=[("own car","OWN CAR",1),("a ditch","a ditch",0),("a Suzuki","a Suzuki",0),("Ono's company,","Ono's company",0),("four-wheel drive.","four-wheel drive",0),("four-wheel drive,","four-wheel drive",0),("selling badly.","selling BADLY",1),("a loss.","a LOSS",1),("no need","no need",0),("to work,","to work",0),("sit still.","SIT STILL",1),("four wheels.","four wheels",0),("Mount Fuji,","Mount Fuji",0),("hot spring.","HOT SPRING",1),("on film,","on film",0),("a cicada","a CICADA",1),("a tree.","a tree",0),("the design.","the design",0),("150 sales","150 sales",0),("a year,","a year",0),("300.","300",1),("A month.","A MONTH",1),("Why?","WHY?",1),("that ditch,","THAT DITCH",1),("snow country","snow country",0),("Suzuki Jimny.","SUZUKI JIMNY",1),("In 1970,","in 1970",0),("five thousand,","FIVE THOUSAND",1),("the 150","the 150",0),("paid back","paid back",0),("American loss.","American loss",0),("tried Mitsubishi","tried Mitsubishi",0),("Mitsubishi passed.","Mitsubishi PASSED",1),("turned down?","TURNED DOWN?",1)]
for k,v in dict(OUT=OUT,SH=SH,K=K,TOTAL=TOTAL,T=T,W=W,LN=LN,KEEP=KEEP,SP=SP).items(): setattr(p2,k,v)
p2.at=at;p2.dur=dur;p2.col=lambda s:p2.ORG if s=="HIS WORDS" else p2.GRN if s=="REPORTED" else (232,236,246)
_card=p2.card
def card(q,rows):   # a row that is too wide gets smaller letters, so that every sign stays inside 1010 pixels
    return _card(q,[None if r is None else (r[0],int(min(r[1],r[1]*890/p2.fnt(r[1]).getlength(r[0]))),r[2]) for r in rows])
p2.card=card
w=lambda s,k=0:[a for a,x,_ in W if x.startswith(s)][k]
# ---------------------------------------------------------------- stamps and cards. Every word is from the locked script
WH,AM,SF,RED=p2.WH,p2.AM,p2.SF,p2.RED;HW,RE,RP="HIS WORDS","REENACTMENT","REPORTED"
both=lambda a,b,y=48:[(HW,a,b,y,20,.86),(RE,a,b,y,575,.86)]; one=lambda s,a,b,x=None:[(s,a,b,48,x if x is not None else (575 if s==RE else 20),.86)]
STAMPS=[*both(0,at("pat")),*one(RE,at("pat"),at("boss")),*both(at("still"),at("count"),30),("OUR TRANSLATION",at("still"),at("count"),122,20,.80),*one(HW,at("count"),at("toy")),*both(at("toy"),at("buy")),*both(at("buy"),at("why")),*both(at("why"),at("jimny")),*one(RP,at("pour"),at("topple")),*one(HW,at("topple"),at("gate")),*one(RP,at("gate"),at("last")),*one(RE,at("last"),T)]
B150=w("150");H300=w("300.")-.08;CT=w("country")-.05
CARDS=[("open",0,at("rope"),205,[("HIS OWN CAR.",100,WH),("ON PURPOSE.",100,AM)],None),("rope",at("rope"),at("pat"),205,[("ONE ROPE",112,WH)],None),
("ono",at("pat"),w("built"),205,[("SADAYOSHI ONO,",80,AM),("HOPE MOTOR",80,WH)],None),("spec",w("built"),at("boss"),205,[("360 CC",100,WH),("4 WHEELS DRIVEN",72,AM)],None),
("boss",at("boss"),at("loss"),205,[("OSAMU SUZUKI,",80,AM),("MANAGING DIRECTOR",62,WH)],None),("loss",at("loss"),at("still"),205,[("AMERICA: LOSS",92,RED)],None),("tokyo",at("still"),at("count"),200,[("TOKYO",58,WH)],728),
("two",at("two"),at("toy"),190,[("DRIVEN: 2",100,AM)],None),("fuji",at("toy",.35),at("spring"),205,[("8TH STATION",92,WH),("ABOVE 3,000 M",56,AM)],None),
("film",at("lamp"),at("buy"),205,[("8 MM FILM",96,WH),("FOOTAGE NOT FOUND",56,AM)],None),
("buy",at("buy"),at("one"),205,[("SUZUKI BUYS",92,WH),("THE DESIGN",92,AM)],None),("eng",B150-.05,at("him"),205,[("ENGINEERS:",50,SF),("150 A YEAR",92,WH)],None),
("him1",H300,at("month"),205,[("HIM:",50,SF),("300 A MONTH",92,AM),None,("HIS BOOK: 500 A MONTH",36,SF)],None),("him2",at("month"),at("why"),205,[("HIM:",50,SF),("300 A MONTH",92,AM),None,("HIS BOOK: 500 A MONTH",36,SF)],None),
("reason",at("why"),CT,205,[("THE MAIN REASON",92,WH)],None),("snow",CT,at("jimny"),205,[("SNOW COUNTRY",100,WH)],None),
("jimny",at("jimny",.70),at("pour"),205,[("JIMNY",124,AM),("ON SALE APRIL 1970",56,WH)],None),("sold",w("five")-.05,at("topple"),205,[("4,926 SOLD",108,AM),("IN JAPAN, 1970",64,WH)],None),
("back",w("paid")-.05,at("gate"),205,[("LOSS PAID BACK",92,WH)],None),("mitsu",w("passed.")-.04,at("last"),205,[("MITSUBISHI: PASSED",76,WH)],None),("last",at("last"),T,205,[("WHICH HIT GOT",84,WH),("TURNED DOWN?",96,AM)],None)]
# ---------------------------------------------------------------- the small cars: a real two-stroke Trabant, played faster or slower, nothing synthesised (sound/CREDITS.md)
_tr=librosa.load(H/"sound/trabant_412819_preview_hq.mp3",sr=SR,mono=True)[0];_e=np.sqrt(np.convolve(_tr**2,np.ones(SR//4)/(SR//4),"same"));_tr=np.clip(_tr/np.maximum(_e,.02)*.12,-1,1)
def trab(points,d,start=12.):
    """points: (second, speed of the recording). start: where in the recording it begins (12 to 23 s: pulling, 1 to 7 s: idling)."""
    x=tt(d);r=np.interp(x,*zip(*points));p=(start*SR+np.cumsum(r));p=np.minimum(p,len(_tr)-2);y=np.interp(p,np.arange(len(_tr)),_tr);return nm(np.tanh(1.7*nm(bp(y,55,5200))))
# ---------------------------------------------------------------- effects that part 1 did not have
def twang(d=.9,f0=92):
    x=tt(d);f=f0*(1+.55*np.exp(-x*16));p=2*np.pi*np.cumsum(f)/SR;return nm(sum(np.sin(p*h*(1+.0009*h*h))*np.exp(-x*(4.5+2.2*h))/h**.7 for h in range(1,9))+.7*nm(bp(nz(d),700,5200))*np.exp(-x*55))
def crunch(d=.9):
    x=tt(d);y=nm(bp(nz(d),120,1800))*np.exp(-x*13)+.6*fx("clang",d)*np.exp(-x*5)+.9*fx("thud",d);r=np.random.default_rng(6)
    for q in r.uniform(.02,.32,9): i=int(q*SR);k=int(.05*SR);y[i:i+k]+=.5*nm(bp(r.standard_normal(k),600,6000))*np.exp(-np.arange(k)/SR*90)
    return nm(y)
def slap(d=.5): x=tt(d);return nm(nm(bp(nz(d),90,700))*np.exp(-x*17)+.5*nm(bp(nz(d),900,4200))*np.exp(-x*28)*(1+np.sin(2*np.pi*31*x)))
def projector(d):
    y=np.zeros(int(d*SR));k=int(.035*SR);r=np.random.default_rng(8)
    for i in range(int(d*18)): a=int(i/18*SR);q=nm(bp(r.standard_normal(k),900,5200))*np.exp(-np.arange(k)/SR*130)*(1 if i%2 else .65);y[a:a+k]+=q[:len(y)-a]
    return nm(y+.10*nm(bp(nz(d),120,900)))
def cicada(d): x=tt(d);return nm(bp(nz(d),3600,6800)*(.5+.5*np.sin(2*np.pi*96*x))**2*(.55+.45*np.sin(2*np.pi*3.2*x-1.2)))*np.interp(x,[0,.35,d*.75,d],[0,.8,1,.1])
def water(d): x=tt(d);y=bp(nz(d),250,1500)*(1+.5*np.sin(2*np.pi*.8*x));y=.35*nm(y);r=np.random.default_rng(9);[y.__setitem__(slice(a:=int(q*SR),a+int(.09*SR)),y[a:a+int(.09*SR)]+(.5*np.sin(2*np.pi*(g:=r.uniform(420,900))*(z:=tt(.09))*(1+2*z))*np.exp(-z*45))[:len(y)-a]) for q in np.sort(r.uniform(0,max(.1,d-.1),int(d*5)))];return nm(y)
def steps(n,gap=.32): y=np.zeros(int((n*gap+.4)*SR));[y.__setitem__(slice(a:=int(i*gap*SR),a+int(.16*SR)),nm(bp(nz(.16),180,2600)*np.exp(-tt(.16)*30))*(1-.14*i)) for i in range(n)];return y
def bent(d,m0,m1,g=.7): x=tt(d);hz=440*2**((np.interp(x,[0,d*.25,d],[m0,m0,m1])-69)/12);p=2*np.pi*np.cumsum(hz)/SR;return nm(sum(np.sin(p*h)/h**1.4 for h in(1,2,3,4))*np.minimum(1,x*30)*np.minimum(1,(d-x)*8))
def strg(d,m): x=tt(d);hz=440*2**((m-69)/12);p=2*np.pi*hz*x+1.2*np.sin(2*np.pi*5.2*x)*np.minimum(1,x);return nm(sum(np.sin(p*h)/h for h in range(1,8))*np.minimum(1,x*5)*np.minimum(1,(d-x)*5))
click=lambda f=900,d=.09:nm(np.sin(2*np.pi*f*tt(d))*np.exp(-tt(d)*70)+.6*nm(bp(nz(d),1200,7000))*np.exp(-tt(d)*140))
def music():
    """D minor pentatonic, 112 beats, small and dry: plucked line and walking bass. Cheeky for the ditch, sour for the loss, floating in the spring, bare on "Why?", wide for the Jimny, and at the end back to the first bar."""
    B=60/112;y=np.zeros(int((T+3)*SR));hz=lambda m:440*2**((m-69)/12)
    def put(a,s,v):
        i=int(a*SR)
        if 0<=i<len(y): y[i:i+len(s)]+=v*s[:len(y)-i]
    def bass(m,d): x=tt(d);p=2*np.pi*hz(m)*x;return np.tanh(1.6*(np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p)))*np.minimum(1,x*150)*np.exp(-x*4)*np.minimum(1,(d-x)*50)
    def pluck(m,d=.5,b=1.1): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*h*x)*np.exp(-x*(7+5*h))/h**b for h in range(1,7))
    def pad(m,d): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*c*x)+.25*np.sin(4*np.pi*hz(m)*c*x) for c in(.996,1,1.005))/3*np.minimum(1,x*2.5)*np.minimum(1,(d-x)*2.5)
    x=tt(.35);kick=np.sin(2*np.pi*(48*x+2.2*(1-np.exp(-x*32))))*np.exp(-x*11);x=tt(.12);wood=np.sin(2*np.pi*760*x)*np.exp(-x*55);x=tt(.05);hat=nm(bp(nz(.05),6500,14000))*np.exp(-x*90)
    WHY=at("why");SEC=[(0,"cheek"),(at("badly"),"thin"),(at("boss"),"sour"),(at("count"),"cheek"),(at("two"),"none"),(at("toy"),"thin"),(at("spring"),"float"),(at("lamp"),"thin"),(at("buy"),"cheek"),(at("month"),"none"),(at("snow"),"float"),(at("jimny"),"big"),(at("topple"),"thin"),(at("line"),"big"),(at("gate"),"sour"),(at("last"),"cheek"),(T+1,"none")]
    line=[62,None,65,67,None,65,62,60, 57,None,60,62,None,65,62,None];lineB=[69,67,65,67,69,72,69,67, 65,67,69,65,62,65,67,69]
    for i in range(int(T/(B/2))+1):
        a=i*B/2;s=[k for q,k in SEC if q<=a+.01][-1];bar=(i//8)%4;root=[38,38,34,36][bar];ch=[[62,65,69],[62,65,69],[58,62,65],[60,64,67]][bar]
        if s=="none": continue
        if s in("sour","float","thin","big") and i%8==0:
            for m in ch: put(a,pad(m-(12 if s=="sour" else 0),B*4.2),{"sour":.13,"float":.14,"thin":.07,"big":.12}[s])
        if s in("cheek","big"):
            put(a,bass(root+[0,0,7,0,12,0,7,5][i%8],B*.42),.55 if i%2==0 else .22);m=(line if s=="cheek" else lineB)[i%16]
            if m: put(a,pluck(m+12 if s=="big" else m,.42),.34);s=="big" and put(a,pluck(m+24,.3),.10)
            if i%4==0: put(a,kick,.75)
            if i%4==2: put(a,wood,.24)
            put(a+B/4,hat,.10)
        elif s=="thin":
            if i%4==0: put(a,bass(root,B*.8),.40)
            if i%8 in(3,6): put(a,pluck(ch[i%3]+12,.4),.18)
            if i%2==0: put(a,wood,.10)
        elif s=="sour":
            if i%8==0: put(a,bass(root-2 if bar==3 else root,B*1.6),.45)
            if i%8==4: put(a,pluck(ch[1]-1,.7),.20)
        elif s=="float":
            put(a,pluck([74,69,65,69,72,67,64,67][i%8],.7,1.5),.20)
    e=np.ones(len(y))
    for a,b in((at("two",.10),at("toy")),(at("month",.55),at("snow")),(WHY-.02,at("snow",.55))): i,j=int(a*SR),int(b*SR);e[i:j]=0;k=int(.03*SR);e[i-k:i]=np.linspace(1,0,k)
    y*=e;i=int(at("last",.7)*SR);r=fx("riser",T-at("last",.7));y=y[:int(T*SR)];y[i:i+len(r)]+=.35*r[:len(y)-i];return nm(y)
def sound():
    N=int(T*SR);v=np.zeros(N);s=np.zeros(N+4*SR);e=np.zeros(N+4*SR)
    for n,a,_ in LN: y=librosa.load(OUT/"voice"/f"{n}.wav",sr=SR)[0];i=int(a*SR);v[i:i+len(y)]+=y[:N-i]
    def put(t,y,g,b=s): i=max(0,int(t*SR));b[i:i+len(y)]+=g*y[:max(0,len(b)-i)]
    P=lambda n,d,g,k,l=.4: put(at(n,d),fx(k,l),g);en=lambda t,y,g,a=.03,b=.08: put(t,fade(y,a,b),g,e)
    for n,k,g in [("push","farm",.05),("land","farm",.05),("rope","farm",.04),("dig","farm",.04),("lurch","farm",.05),("pat","farm",.05),("badly","farm",.06),("boss","room",.07),("loss","room",.07),("still","room",.09),("count","night",.05),("toy","room",.06),("tail","farm",.05),("buy","room",.06),("one","room",.06),("him","room",.06),("jimny","shop",.05),("gate","night",.08),("last","farm",.05)]: put(at(n),fade(amb(k,dur(n)+.1)),g)
    # 1: shove, crunch and mud at 1.02 s, rope at 2.17 s, the small car pulls until the saloon comes free at 3.52 s
    put(.05,fx("cloth",.5),.14);put(.25,fx("whoosh",.75),.22);put(1.00,crunch(),1.0);put(1.05,slap(),.62);put(1.32,slap(.35),.24);put(2.15,twang(),.95)
    d=at("pat")-.75;en(.75,trab([(0,.75),(.9,1.05),(1.40,1.18),(1.50,.80),(2.7,1.02),(3.0,1.35),(d,1.0)],d,12.)*np.interp(tt(d),[0,2.9,3.15,d],[1,1,.45,.25]),.80,.10,.25)
    for q in(2.3,2.5,2.72,2.95,3.2): put(q,slap(.25),.14)
    put(3.52,slap(.6),.50);put(3.60,fx("whoosh",.6),.22);put(4.25,fx("thud",.4),.35)
    # 2: hand on tin twice, canvas snap, steps going away
    P("pat",.35,.40,"clunk",.25);P("pat",.62,.40,"clunk",.25);P("pat",1.15,.32,"whoosh",.5);P("pat",1.42,.45,"cloth",.3);P("pat",1.45,.34,"card",.18);put(at("badly",.52),steps(3,.28),.30)
    # 3: suitcase, falling note, papers, clock
    P("boss",.25,.36,"thud",.3);P("boss",.27,.22,"clunk",.25);P("loss",.10,.45,"click",.15);put(at("loss",.35),bent(1.05,62,43),.20)
    P("still",.18,.32,"paper",.5);P("still",.74,.34,"paper",.55);P("still",1.05,.30,"clunk",.25)
    for i in range(3): put(at("still",1.35+.42*i),click(1500,.06),.16)
    # 4: four ticks on the counted wheels, one flat clunk
    for i,q in enumerate((.10,.52,1.02,1.50)): put(at("count",q),click([780,880,980,1170][i]),.42)
    P("two",.16,.75,"clunk",.45);P("two",.16,.45,"thud",.35)
    # 5: paper tap, doubtful low string, engine leaves, water
    P("toy",.45,.42,"card",.18);P("toy",.47,.20,"paper",.25);put(at("toy",1.15),strg(1.1,38),.15);d=dur("tail")+.5;en(at("tail"),trab([(0,1.0),(.5,1.2),(d,.92)],d,16.)*np.interp(tt(d),[0,.2,d],[.75,1,.05]),.55);put(at("spring"),fade(water(dur("spring")),.25,.2),.26)
    # 6: projector, slow two-stroke, one call
    P("lamp",.08,.42,"click",.15);d=dur("lamp")+dur("crawl")+dur("cicada");put(at("lamp",.10),fade(projector(d-.12),.05,.10),.26);d=dur("crawl")+.02;en(at("crawl"),bp(trab([(0,.62),(d,.66)],d,13.),90,2600),.50);put(at("cicada"),cicada(dur("cicada")),.30)
    # 7: paper, a small click, a heavier one, eleven in a roll
    P("buy",.12,.30,"paper",.6);P("buy",.80,.30,"card",.2);P("buy",1.0,.24,"paper",.35)
    for q in(.34,.92,1.50): put(at("one",q),click(1150),.24)
    put(at("one",2.95),click(900,.06),.12);P("him",.82,.55,"clunk",.25);P("him",.82,.35,"thud",.25)
    for i in range(11): put(at("month",.05+i*.046),fx("clunk",.16),.20+.02*i);put(at("month",.05+i*.046),click(800+40*i),.10)
    # 8: nothing under "Why?", the rope answers, wind over snow
    put(at("why",.62),twang(1.0,86),.80);d=dur("snow")+.9;put(at("snow",-.1),fade(nm(bp(nz(d),220,1100)*(1+.6*np.sin(2*np.pi*.45*tt(d)))),.4,.5),.16)
    # 9: the engine drops in, a light two-stroke fires, then many; the stack falls; the line climbs
    P("jimny",1.20,.70,"clunk",.35);P("jimny",1.20,.40,"thud",.3);d=dur("jimny")-1.28;en(at("jimny",1.28),trab([(0,.7),(.12,1.7),(d,1.45)],d,14.),.85,.01,.05);d=dur("pour");y=sum(np.roll(trab([(0,a),(d,a*1.08)],d,q),i*900)*g for i,(a,q,g) in enumerate(((1.35,12.,1),(1.18,14.5,.8),(1.55,17.,.7))));en(at("pour"),nm(y)*np.interp(tt(d),[0,.4,1.6,d],[.7,1,.8,.35]),.62)
    r=np.random.default_rng(3)
    for q in np.sort(r.uniform(.05,1.9,16)): put(at("pour",q),fx("clunk",.14),r.uniform(.10,.22))
    for i,q in enumerate((1.30,1.42,1.58,1.66,1.80,1.95,2.10)): P("topple",q,.34-.03*i,"clunk",.2);put(at("topple",q+.02),click(700+60*i),.16)
    put(at("line",.15),bent(1.7,43,67),.24)
    # 10: idle, gate, the rope drags, the last push runs into the first crunch
    d=3.6;en(at("gate"),trab([(0,.60),(d,.58)],d,2.)*np.interp(tt(d),[0,.45,.9,3.2,3.45,d],[.15,.2,.8,.8,.25,0]),.42);P("gate",2.45,.60,"clunk",.4);P("gate",2.45,.35,"clang",.5);P("gate",3.42,.30,"click",.12);d=dur("last");put(at("last"),fade(nm(bp(nz(d),300,2400)*(1+.6*np.sin(2*np.pi*7*tt(d)))),.05,.25),.14);P("last",.70,.18,"cloth",.5)
    y0,y1=int(at("why",-.01)*SR),int(at("why",.60)*SR);k=int(.02*SR)
    for b in(s,e): b[y0-k:y0]*=np.linspace(1,0,k);b[y0:y1]=0
    def rms(x): b=x[:len(x)//2400*2400].reshape(-1,2400);q=np.sqrt((b**2).mean(1));return np.sqrt((q[q>q.max()*.06]**2).mean())
    m=music();s=(s+.60*e)[:N];k=rms(s);R=rms(v);sf.write(OUT/"voice_only.wav",v/np.abs(v).max()*.9,SR);env=np.convolve(np.abs(v),np.ones(9600)/9600,"same")*1.25;duck=1-.45*np.clip(env/(.6*R),0,1)
    m*=.20*R/rms(m);s*=.30*R/k;cap=.60*np.abs(v).max();s=cap*np.tanh(s/cap);m*=duck;s*=1-.62*(1-duck)/.45
    print("music %.1f dB, effects %.1f dB against the voice"%(20*np.log10(rms(m)/R),20*np.log10(rms(s)/R)));mix=v+s+m;mix[-int(.012*SR):]*=np.linspace(1,0,int(.012*SR));sf.write(OUT/"raw.wav",mix/max(1,np.abs(mix).max()/.95),SR);sf.write(OUT/"effects_only.wav",s/np.abs(s).max()*.9,SR);sf.write(OUT/"music_only.wav",m/np.abs(m).max()*.9,SR)
    subprocess.run(["ffmpeg","-y","-v","error","-i",OUT/"raw.wav","-af",f"loudnorm=I=-14:TP=-1.5:LRA=9,volume={GAIN}dB,alimiter=limit=0.84:level=false","-ar",str(SR),"-t",f"{T:.4f}",OUT/"mix.wav"],check=True)
GAIN=2.4
def layers():
    """every sign as (picture, x, y, from, to), in the order they lie on the film"""
    L=[]
    for s,a,b,y,x,z in STAMPS: p=p2.stamp(s);im=p2.Image.open(p);p=OUT/f"{p.stem}_{int(z*100)}.png";im.resize((int(im.width*z),int(im.height*z)),p2.Image.LANCZOS).save(p);L.append((p,x,y,a,b))
    for q,a,b,y,rows,x in CARDS: p,c=p2.card(q,rows);L.append((p,c if x is None else x,y,a,b))
    return L
cuts={c for k in K.values() for c in k}
def film(half):
    sz="540x960" if half else "1080x1920";args=[];flt=[];n=len(SH)
    for i,(k,c) in enumerate(SH): args+=["-i",shot(k,half)];flt.append(f"[{i}:v]trim=end_frame={c},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p[v{i}]")
    args+=["-i",OUT/"mix.wav"];flt.append("".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1[c0]");lay=layers();hard=lambda x:abs(x*FPS-round(x*FPS))<.01 and round(x*FPS) in cuts;starts={(l[0].name,round(l[3]*FPS)) for l in lay};ends={(l[0].name,round(l[4]*FPS)) for l in lay}
    for j,(p,x,y,a,b) in enumerate(lay):
        L=b-a;hi=hard(a) or (p.name,round(a*FPS)) in ends;ho=hard(b) or any(abs(l[3]-b)<.01 for l in lay);e=2/FPS if hi else 0
        fx_=("" if hi else ",fade=in:st=0:d=0.1:alpha=1")+("" if ho else f",fade=out:st={L+e-.15:.3f}:d=0.15:alpha=1")
        args+=["-loop","1","-framerate","30","-t",f"{L+e+.1:.3f}","-i",p];flt.append(f"[{n+1+j}:v]format=rgba{fx_},setpts=PTS+{a-e}/TB[s{j}]");flt.append(f"[c{j}][s{j}]overlay=x={x}:y={y}:eof_action=pass:enable='between(t,{a-.01},{b-(.02 if ho and b<T else 0)})'[c{j+1}]")
    flt.append(f"[c{len(lay)}]subtitles={OUT/'subs.ass'}:fontsdir={p2.P1/'assets'},scale={sz.replace('x',':')},format=yuv420p[o]");out=OUT/("preview.mp4" if half else "jimny.mp4")
    subprocess.run(["ffmpeg","-y","-v","error",*map(str,args),"-filter_complex",";".join(flt),"-map","[o]","-map",f"{n}:a","-frames:v",str(TOTAL),"-c:v","libx264","-crf","17" if not half else "23","-preset","medium" if not half else "veryfast","-r",str(FPS),"-c:a","aac","-b:a","256k","-movflags","+faststart",str(out)],check=True);print(out,T)
def shot(k,half):
    """the rendered shot; half = the half-size draft"""
    d=OUT/"jimny"/("shots_preview" if half else "shots");q=sorted(d.glob(f"*{k}.mp4"));q=[x for x in q if x.stem.split("_")[-1]==k];assert q,f"no picture for {k} in {d}";return q[0]
if __name__=="__main__":
    a=sys.argv[1:];p2.ass();p2.srt(OUT/"jimny.srt")
    if "cards" in a: print([(p.name,x,y,p2.Image.open(p).size,round(u,2),round(q,2)) for p,x,y,u,q in layers()]);sys.exit()
    if "film" not in a: sound()
    if "sound" not in a: film("half" in a)
