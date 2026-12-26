"""Cuts "310 km/h on the Display, 130 mph in Court": python make.py [sound|cards|half]   (needs out/voice/*.wav and the rendered shots)
Same tools as part 1 (../nagata1/make.py): voice, music and effects, captions, evidence stamps. New here: number cards and a long engine run cut from the same real recording."""
import sys,json,re,subprocess,pathlib,importlib.util,numpy as np,soundfile as sf,librosa
from PIL import Image,ImageDraw,ImageFont
H=pathlib.Path(__file__).resolve().parent;P1=H.parent/"nagata1";_s=importlib.util.spec_from_file_location("part1",P1/"make.py");p1=importlib.util.module_from_spec(_s);_s.loader.exec_module(p1)
OUT=H/"out";SR=48000;FPS=30;FONT=P1/"assets/ArchivoBlack-Regular.ttf";fx,fade,bp,nm,nz,tt,amb,ts=p1.fx,p1.fade,p1.bp,p1.nm,p1.nz,p1.tt,p1.amb,p1.ts
SH=[(l.split()[0],float(l.split()[1])) for l in open(H/"nagata2_timing.txt") if l.strip() and l[0]!="#"]
SH=[(n,round(d*FPS)) for n,d in SH];K={};f=0
for n,c in SH: K[n]=(f,f+c);f+=c
TOTAL=f;T=TOTAL/FPS;at=lambda n,d=0.:K[n][0]/FPS+d;dur=lambda n:(K[n][1]-K[n][0])/FPS
X=(TOTAL-2079)/FPS   # the tape section grew after the first cut: every fixed time behind it moves by this
# ---------------------------------------------------------------- words
LINES=json.load(open(H/"voice/words.json"));W=[];LN=[];t=0.
for l in LINES: LN.append((l["shot"],t,l["len"]));W+=[(t+a,x,t+l["len"]) for a,x in l["words"]];t+=l["len"]+l["gap"]
KEEP={"Supra's","Max","Power","British","Smokey","Nagata","Top","Gear","Option","Japanese","Britain"}
SP=[("310 kilometres","310 kilometres",0),("Max Power","Max Power",0),("130 miles","130 miles",0),("Smokey Nagata","SMOKEY NAGATA",1),("for 200.","for 200",0),("film crew","film crew",0),("197.","197",1),("of 200.","of 200",0),("three police cars","three police cars",0),("He's arrested.","HE'S ARRESTED",1),("186 miles","186 miles",0),("at 130,","at 130",0),("190 pounds,","190 POUNDS",1),("And 28 days","28 DAYS",1),("morally wrong.","MORALLY WRONG",1),("What for?",None,0),("part three.","part three",0)]
def captions():
    """one or two words at a time; None = a card in the picture carries the words"""
    R=[];i=0;w=[x[1] for x in W];pure=lambda s:re.sub(r"[.,:?]","",s)
    while i<len(W):
        for s,show,hot in SP:
            k=len(s.split())
            if " ".join(w[i:i+k])==s: break
        else:
            k=1;hot=0;p=pure(w[i]);nxt=any(" ".join(w[i+1:i+1+len(s.split())])==s for s,_,_ in SP)
            if not re.search(r"[.,:?]$",w[i]) and i+1<len(W) and W[i+1][2]==W[i][2] and not nxt and len(p)+len(pure(w[i+1]))<=14: k=2
            show=" ".join(q if q in KEEP else q.lower() for q in map(pure,w[i:i+k]))
        R.append([W[i][0],W[i+k-1][2],show,hot]);i+=k
    for a,b in zip(R,R[1:]): a[1]=min(a[1],b[0])
    R[-1][1]=T;return R
def ass():
    ev=[]
    for a,b,s,hot in captions():
        if s: ev.append(f"Dialogue: 1,{ts(max(0,a-.03))},{ts(b-.03)},{'Hot' if hot else 'Cap'},,0,0,0,,{{\\pos(540,1345)\\fscx{80 if hot else 92}\\fscy{80 if hot else 92}\\t(0,{90 if hot else 60},\\fscx100\\fscy100)}}{s}")
    head=p1.HEAD.replace("Archivo Black,118","Archivo Black,92");(OUT/"subs.ass").write_text(head+"\n".join(ev)+"\n")
def srt(p):
    g=lambda x:f"{int(x//3600):02}:{int(x//60%60):02}:{int(x%60):02},{int(round(x%1*1000))%1000:03}";o=[];i=n=0;end=lambda s:re.search(r"[.,:?]$",s)
    while i<len(W):
        j=i
        while j+1<len(W) and not end(W[j][1]) and j-i<6: j+=1
        if j+1<len(W) and end(W[j+1][1]) and not end(W[j][1]): j+=1
        b=W[j+1][0] if j+1<len(W) and W[j+1][2]==W[j][2] else W[j][2];n+=1;o.append(f"{n}\n{g(W[i][0])} --> {g(b)}\n{' '.join(x[1] for x in W[i:j+1])}\n");i=j+1
    p.write_text("\n".join(o))
# ---------------------------------------------------------------- stamps and cards. Every word here is from the locked script
ORG,RED,GRN=(255,190,70),(255,96,80),(150,205,255)
STAMPS=[("REPORTED, MAX POWER",0,8.0,112),("HIS WORDS",12.1,14.9,205),("REPORTED, MAX POWER",15.0,17.0,205),("REPORTED, TOP GEAR",17.07,21.4,205),("REPORTED, MAX POWER",21.46,23.83,205),("DISPUTED",23.9,28.7,85),("REPORTED, OPTION AND MAX POWER",29.0,33.15,205),("HIS WORDS",33.22,37.27,205),("REPORTED, OPTION",37.33,39.87,205),("HIS WORDS",39.91,42.75,205),("DISPUTED",at("hide"),at("cell"),150),("HIS WORDS",44.95,46.55,60),("HIS WORDS",46.55,48.18,742),("REPORTED, MAX POWER",48.24,50.63,377),("REPORTED, MAX POWER",50.63,53.53,175),("HIS WORDS",58.9,60.93,205),("REPORTED",65.2,67.75,205)]
late=lambda r,k:[tuple(v+X if i in(k,k+1) and q[k]>44 and v!=T else v for i,v in enumerate(q)) for q in r];STAMPS=late(STAMPS,1)
col=lambda s:ORG if s=="HIS WORDS" else RED if s=="DISPUTED" else GRN
fnt=lambda z:ImageFont.truetype(str(FONT),z)
def stamp(s):
    z=46
    while fnt(z).getlength(s)>830: z-=1
    f=fnt(z);b=f.getbbox(s);w,h=b[2]-b[0]+64,96;im=Image.new("RGBA",(w+60,h+110),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((30,50,30+w,50+h),14,fill=(20,18,30,215),outline=col(s)+(255,),width=7);d.text((62-b[0],50+(h-(b[3]-b[1]))/2-b[1]),s,font=f,fill=col(s)+(255,));im=im.rotate(2.5 if w>700 else 4,resample=Image.BICUBIC);p=OUT/f"stamp_{re.sub('[^A-Z]+','_',s)}.png";im.save(p);return p
WH,AM,SF=(250,250,255),(255,186,62),(196,204,226)
# name, from, to, y, rows of (text, size, colour)
A=[("SUPRA DASHBOARD READING:",46,SF),("310 KM/H",128,AM),("ABOUT 193 MPH",84,WH),("OUR CONVERSION",38,SF)]
CARDS=[("open1",0,at("dock"),285,A),("open2",at("paper"),8.0,285,A+[None,("POLICE IN COURT:",46,SF),("130 MPH",84,WH)]),
("target",10.55,12.05,330,[("TARGET: 200 MPH",84,WH)]),("police",29.65,33.15,350,[("THREE POLICE CARS",76,WH)]),
("format",37.95,39.87,350,[("JAPANESE FORMAT,",76,WH),("HARD TO CHECK",76,WH)]),
("over",40.30,42.75,350,[("300+ KM/H",104,AM),("= 186+ MPH",84,WH)]),("names",at("hide"),at("cell"),302,[("DIARIOMOTOR / CAR THROTTLE",44,RED)]),("hidden",at("hide"),at("cell"),410,[("HIDDEN TAPE?",112,WH)]),("years",46.55,48.18,648,[("HOW MANY YEARS?",62,WH)]),
("court1",48.95,50.63,532,[("POLICE IN COURT, 130 MPH:",46,AM),("WHEN STOPPED",70,WH)]),
("court2",50.63,53.15,330,[("DASHBOARD READING, 310 KM/H",46,AM),("(ABOUT 193 MPH, OUR CONVERSION):",36,SF),("BEFORE THE STOP",70,WH),None,("POLICE IN COURT, 130 MPH:",46,AM),("WHEN STOPPED",70,WH)]),
("fine",55.02,56.70,205,[("£155 + £35 = £190",88,WH)]),("ban",56.95,58.84,205,[("28-DAY DRIVING BAN",78,WH)]),
("quote",59.35,60.93,350,[("“I know it's morally wrong,",56,WH),("but it is what it is.”",56,WH),("TOP GEAR, 2020",40,SF)]),
("y2008",61.05,62.70,330,[("2008",150,AM)]),("whatfor",67.81,T,330,[("WHAT FOR?",124,WH)])]
CARDS=late(CARDS,1)
def card(n,rows):
    LH=1.16;h=sum(26 if r is None else r[1]*LH for r in rows)+52;w=max(fnt(r[1]).getlength(r[0]) for r in rows if r)+92;assert w<=1010,(n,w)
    im=Image.new("RGBA",(int(w),int(h)),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),30,fill=(14,14,28,205));y=26
    for r in rows:
        if r is None: d.line((60,y+13,w-60,y+13),fill=(255,255,255,70),width=3);y+=26;continue
        s,z,c=r;f=fnt(z);d.text((w/2,y+z*LH/2),s,font=f,fill=c+(255,),anchor="mm");y+=z*LH
    p=OUT/f"card_{n}.png";im.save(p);return p,int((1080-w)/2)
# ---------------------------------------------------------------- the engine: grains of the real RB26 recording, joined where the waves line up (see ../nagata1/sound/CREDITS.md)
real=lambda n:nm(librosa.load(P1/"sound"/f"rb26_{n}.flac",sr=SR)[0]);ENG=1.35
def drive(points,d,seed=1):
    """points: (second, firing note in Hz). Only grains of the recording, played faster or slower to follow the note; nothing is synthesised."""
    y=real("pull");e=np.sqrt(np.convolve(y**2,np.ones(4800)/4800,"same"));y=y/np.maximum(e,.05*e.max())*.2;src=np.array([152,158,158,158,158,158,164,164,164,169,169,175,175,181,187,187,193,199,205,210,216,222,222.]);st=np.arange(len(src))*.1
    r=np.random.default_rng(seed);g=int(.26*SR);hop=g//2;win=np.hanning(g);n=int(d*SR);o=np.zeros(n+2*g);x=np.arange(g)
    for a in range(0,n,hop):
        f=np.interp(a/SR,*zip(*points));c=np.interp(np.clip(f,160,215),src[4:],st[4:]);c=np.clip(c+r.uniform(-.12,.12),.3,1.75);rate=f/np.interp(c,st,src);p=c*SR;best=(-9e9,0)
        if a:
            ref=o[a:a+hop]
            for k in np.linspace(0,SR/np.interp(c,st,src),40):
                q=np.interp(p+k+x[:hop:4]*rate,np.arange(len(y)),y);v=float((q*ref[::4]).sum())
                if v>best[0]: best=(v,k)
        o[a:a+g]+=win*np.interp(p+best[1]+x*rate,np.arange(len(y)),y)
    return nm(o[:n])
def siren(d,lo=620,hi=1250,rate=.42):
    x=tt(d);f=lo+(hi-lo)*(.5-.5*np.cos(2*np.pi*rate*x));p=2*np.pi*np.cumsum(f)/SR;return nm(bp(np.tanh(1.6*np.sin(p))+.25*np.sin(2*p),350,4200))
def music():
    """A minor, 104 beats: low and tense for the numbers, driving on the road, dead on '200', light for the drive to the station, nothing at the folder, wide for the ring."""
    B=60/104;y=np.zeros(int((T+3)*SR));hz=lambda m:440*2**((m-69)/12)
    def put(a,s,v):
        i=int(a*SR)
        if 0<=i<len(y): y[i:i+len(s)]+=v*s[:len(y)-i]
    def bass(m,d): x=tt(d);p=2*np.pi*hz(m)*x;return np.tanh(1.9*(np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p)))*np.minimum(1,x*150)*np.exp(-x*3)*np.minimum(1,(d-x)*50)
    def pluck(m,d=.5,b=1.1): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*h*x)*np.exp(-x*(6+5*h))/h**b for h in range(1,6))
    def pad(m,d): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*c*x)+.25*np.sin(4*np.pi*hz(m)*c*x) for c in(.996,1,1.005))/3*np.minimum(1,x*2.5)*np.minimum(1,(d-x)*2.5)
    x=tt(.35);kick=np.sin(2*np.pi*(46*x+2.4*(1-np.exp(-x*30))))*np.exp(-x*10);x=tt(.2);snap=nm(bp(nz(.2),1100,5000))*np.exp(-x*24);x=tt(.05);hat=nm(bp(nz(.05),6500,15000))*np.exp(-x*85);x=tt(.12);tick=np.sin(2*np.pi*1900*x)*np.exp(-x*70)
    SEC=[(0,"tense"),(at("dock"),"dark"),(at("launch"),"work"),(at("lean"),"tense"),(at("tape"),"dark"),(at("again"),"work"),(at("score"),"tense"),(27.92,"none"),(at("cops"),"tense"),(31.9,"none"),(at("gentle"),"farm"),(at("tapeout"),"dark"),(at("hide"),"none"),(at("cell"),"none"),(at("court"),"dark"),(50.1+X,"none"),(at("money",.2),"farm"),(at("older"),"none"),(at("cover"),"tense"),(at("ring"),"big"),(at("needle"),"tense"),(67.75+X,"none"),(T+1,"none")]
    for i in range(int(T/(B/2))+1):
        a=i*B/2;s=[k for q,k in SEC if q<=a+.01][-1];bar=(i//8)%4;root=[33,29,36,31][bar];ch=[[57,60,64],[57,60,65],[55,60,64],[55,59,62]][bar]
        if s=="none": continue
        if i%8==0:
            for m in ch: put(a,pad(m,B*4.2),{"dark":.10,"farm":.09,"work":.07,"tense":.11,"big":.15}[s])
        if s in("dark","tense"):
            if i%8==0: put(a,bass(root,B*1.6),.45)
            put(a,tick,.10 if i%2 else .16)
            if s=="tense" and i%2==0: put(a,kick,.6);put(a,bass(root,B*.45),.4)
        elif s=="farm":
            put(a,pluck([69,72,76,72,74,72,69,67][i%8]-(2 if bar==3 else 0),.6),.26)
            if i%4==0: put(a,bass(root+12,B*.9),.38);put(a,kick,.4)
        else:
            big=s=="big";put(a,bass(root+(12 if i%4==3 else 0),B*.43),.55);put(a,pluck(ch[i%3]+12,.45,.9) if big else pluck([69,64,69,72,71,69,64,62][i%8],.3),.24 if big else .16)
            if i%2==0: put(a,kick,.85)
            if i%4==2: put(a,snap,.36)
            put(a+B/4,hat,.15)
    e=np.ones(len(y))                                     # hard silences: pads and tails stop there as well
    for a,b in((27.92,at("cops")),(31.9,at("gentle")),(at("hide"),at("court")),(50.1+X,at("money",.2)),(67.75+X,at("end",.0)+9)): i,j=int(a*SR),int(b*SR);e[i:j]=0;k=int(.03*SR);e[i-k:i]=np.linspace(1,0,k)
    y*=e;z=pad(33,2.6)+.5*pad(40,2.6);i=int(at("older")*SR);y[i:i+len(z)]+=.30*z[:len(y)-i]
    z=(pad(33,T-67.8-X+.4)+.5*pad(40,T-67.8-X+.4));i=int((67.8+X)*SR);y=y[:int(T*SR)];z=z[:len(y)-i];y[i:]+=.30*z;return nm(y)
def sound():
    N=int(T*SR);v=np.zeros(N);s=np.zeros(N+4*SR);e=np.zeros(N+4*SR)
    for n,a,_ in LN: y=librosa.load(OUT/"voice"/f"{n}.wav",sr=SR)[0];i=int(a*SR);v[i:i+len(y)]+=y[:N-i]
    def put(t,y,g,b=s): i=max(0,int(t*SR));b[i:i+len(y)]+=g*y[:max(0,len(b)-i)]
    P=lambda n,d,g,k,l=.4: put(at(n,d),fx(k,l),g)
    for n,k,g in [("dock","room",.10),("launch","night",.05),("tape","night",.10),("cops","night",.06),("gentle","night",.10),("duo","room",.10),("tapeout","room",.06),("slot","room",.06),("speed","room",.05),("hide","room",.05),("cell","room",.07),("court","room",.10),("money","shop",.06),("calendar","shop",.07),("older","shop",.05),("cover","room",.06),("ring","farm",.06)]: put(at(n),fade(amb(k,dur(n)+.1)),g)
    a=at("rush");d=dur("rush")+.03;put(a,fade(drive([(0,236),(d,284)],d,11),.01,.03),ENG*.72,e);d=dur("recall");put(at("recall"),fade(bp(drive([(0,284),(d,288)],d,12),40,420),.02,.03),ENG*.30,e);d=dur("rear")+.02;put(at("rear"),fade(drive([(0,226),(d,286)],d,13),.02,.05),ENG*.62,e)   # the first eight seconds: outside, inside, outside, silence in court
    P("recall",.20,.55,"click",.15);x=tt(dur("recall")-.32);put(at("recall",.30),fade(nm(np.sin(2*np.pi*120*x)+.5*np.sin(2*np.pi*240*x)+.12*np.sin(2*np.pi*1980*x)),.05,.4),.055);P("recall",.28,.22,"bell",.7);put(5.78,fx("paper",.30),.35);put(6.08,fx("thud",.62),.25);P("rear",0,.24,"whoosh",.9);P("dock",.0,.20,"clunk",.25)
    # the road: one long pull, a cut to another run, then away again until the voice says 200
    a=at("launch");d=at("lean")-a+.06;put(a,fade(drive([(0,165),(1.5,262),(1.62,205),(4.2,275),(4.34,222),(7.4,282),(d,286)],d),.02,.08),ENG*.62,e)
    a=at("lean");d=dur("lean")+.02;y=drive([(0,240),(1.0,246),(1.15,226),(1.5,240),(d,232)],d,2);y*=1-.35*(np.sin(2*np.pi*7*tt(d))>.3)*(tt(d)>.85)[:len(y)];put(a,fade(y,.02,.03),ENG*.55,e)
    a=at("bonnet");d=dur("bonnet")+.02;put(a,fade(drive([(0,262),(d,284)],d,3),.02,.03),ENG*.50,e)
    for q in np.cumsum(np.random.default_rng(2).uniform(.05,.10,24)):
        if q<d-.05: put(a+q,fx("clunk",.12),.20)
    P("tape",.05,.42,"tape",.75);P("tape",1.0,.34,"card",.14);P("tape",1.18,.26,"thud",.15)
    a=at("again");d=27.92-a;y=drive([(0,170),(.85,250),(.97,205),(2.4,272),(d,282)],d,4);y*=np.interp(tt(d),[0,.9,1.6,d],[1,1,.55,.62])[:len(y)];put(a,fade(y,.02,.012),ENG*.62,e)
    P("score",.72,.35,"clunk",.2)
    for k,(q,g) in enumerate([(28.95,.12),(29.5,.13),(30.0,.12)]): y=siren(33.15-q,600+40*k,1180+60*k,[.45,.52,2.6][k]);y*=np.interp(tt(33.15-q),[0,1.4,2.9,33.15-q],[.12,1,.8,.22])[:len(y)];put(q,fade(y,.1,.35),g)
    for q in(1.05,1.30,1.62): P("cops",q,.20,"tape",.35)
    P("cops",2.15,.35,"click",.15)
    put(at("gentle"),fade(bp(drive([(0,118),(4.05,122)],4.05,5),40,520),.15,.2),.20,e);[P("gentle",q,.16,"click",.12) for q in(.53,1.21)]
    P("tapeout",.02,.40,"click",.15);P("tapeout",.36,.30,"clunk",.2);P("slot",.25,.18,"cloth",.5);P("slot",.92,.24,"card",.14);put(at("slot"),fade(nm(bp(nz(dur("slot")+dur("speed")),1500,7000)),.4,.4),.035);P("speed",.12,.34,"card",.16);P("hide",0,.24,"low",1.2);P("hide",.38,.22,"cloth",1.2);P("hide",1.70,.28,"thud",.2)
    P("cell",0,.60,"clunk",.45);P("cell",.02,.30,"low",1.4);P("cell",1.55,.16,"whoosh",.6)
    put(50.12+X,fx("thud",.25),.62);put(49.98+X,fx("paper",.25),.22);put(at("folder",.05),fx("paper",.6),.22);put(at("folder",.55),fx("card",.16),.30)
    for i in range(9): P("money",.05+i*.105,.22,"paper",.12)
    for i in range(10): put(at("money",.62+i*.075),nm(sum(np.sin(2*np.pi*f*tt(.35))*np.exp(-tt(.35)*k) for f,k in((3100+90*(i%4),16),(5230+60*(i%3),22),(7900,30)))),.13)
    for i in range(14): P("calendar",.04+i*.05,.16,"card",.09)
    P("calendar",.0,.16,"tape",1.0);P("cover",.95,.40,"cloth",.9);P("ring",0,.34,"whoosh",1.7)
    a=at("cover",.6);d=67.79+X-a;y=bp(drive([(0,112),(2.0,130),(4.4,196),(d,268)],d,6),40,2600);y*=np.interp(tt(d),[0,1.0,4,d],[0,.45,.5,.72])[:len(y)];put(a,fade(y,.05,.012),ENG*.55,e)
    P("needle",.9,.10,"riser",1.65);put(67.81+X,fx("low",1.4),.42)
    def rms(x): b=x[:len(x)//2400*2400].reshape(-1,2400);q=np.sqrt((b**2).mean(1));return np.sqrt((q[q>q.max()*.06]**2).mean())
    m=music();k=rms((s+e)[:N]);s=(s+.75*e)[:N];R=rms(v);env=np.convolve(np.abs(v),np.ones(4800)/4800,"same");duck=1-.45*np.clip(env/(.6*R),0,1)
    m*=.24*R/rms(m);s*=.30*R/k;cap=.55*np.abs(v).max();s=cap*np.tanh(s/cap);m*=duck;s*=1-.35*(1-duck)/.45
    print("music %.1f dB, effects %.1f dB against the voice"%(20*np.log10(rms(m)/R),20*np.log10(rms(s)/R)));mix=v+s+m;mix[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR));sf.write(OUT/"raw.wav",mix/max(1,np.abs(mix).max()/.95),SR);sf.write(OUT/"effects_only.wav",s/np.abs(s).max()*.9,SR)
    subprocess.run(["ffmpeg","-y","-v","error","-i",OUT/"raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=9,volume=2.0dB,alimiter=limit=0.84:level=false","-ar",str(SR),OUT/"mix.wav"],check=True)
ZOOM=",scale=w='2*trunc(540*(1+0.045*max(0,t-1.5)))':h=-2:eval=frame:flags=bicubic,crop=1080:1920"   # keeps the last second of the ring alive
def film(half):
    d=OUT/"nagata2/shots";args=[];flt=[];n=len(SH)
    for i,(k,c) in enumerate(SH): args+=["-i",next(d.glob(f"[0-9][0-9]_{k}.mp4"))];flt.append(f"[{i}:v]trim=end_frame={c},setpts=PTS-STARTPTS,scale=1080:1920{ZOOM if k=="ring" else ""},setsar=1[v{i}]")
    args+=["-i",OUT/"mix.wav"];flt.append("".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1[c0]");lay=[(stamp(s),640 if y==742 else 40,y,a,b)   # 742: beside his head in the cell
          for s,a,b,y in STAMPS]
    for q,a,b,y,rows in CARDS: p,x=card(q,rows);lay.append((p,x,y,a,b))
    hold={"card_open1.png","card_open2.png","card_court1.png","card_court2.png"}
    for j,(p,x,y,a,b) in enumerate(lay):
        # hard in: there on the first frame, so the picture starts two frames early; hard out: there on the last frame of the shot
        L=b-a;hi=a==0 or abs(a-at("hide"))<.01 or p.name in("card_open2.png","card_court2.png");ho=abs(a-at("hide"))<.01 or p.name in("card_open1.png","card_court1.png");e=2/FPS if hi else 0
        fx_=("" if hi else ",fade=in:st=0:d=0.1:alpha=1")+("" if ho else f",fade=out:st={L+e-.15:.3f}:d=0.15:alpha=1")
        args+=["-loop","1","-framerate","30","-t",f"{L+e+.1:.3f}","-i",p];flt.append(f"[{n+1+j}:v]format=rgba{fx_},setpts=PTS+{a-e}/TB[s{j}]");flt.append(f"[c{j}][s{j}]overlay=x={x}:y={y}:eof_action=pass:enable='between(t,{a-.01},{b-(.02 if ho else 0)})'[c{j+1}]")
    flt.append(f"[c{len(lay)}]subtitles={OUT/'subs.ass'}:fontsdir={P1/'assets'},format=yuv420p[o]");out=OUT/("preview.mp4" if half else "nagata_part2.mp4")
    subprocess.run(["ffmpeg","-y","-v","error",*map(str,args),"-filter_complex",";".join(flt),"-map","[o]","-map",f"{n}:a","-frames:v",str(TOTAL),"-c:v","libx264","-crf","17" if not half else "23","-preset","medium" if not half else "veryfast","-r",str(FPS),"-c:a","aac","-b:a","256k","-movflags","+faststart",str(out)],check=True);print(out,T)
if __name__=="__main__":
    a=sys.argv[1:];ass();srt(OUT/"nagata_part2.srt")
    if "cards" in a: [stamp(s[0]) for s in STAMPS];print([(q,card(q,r)[1]) for q,_,_,_,r in CARDS]);sys.exit()
    sound()
    if "sound" not in a: film("half" in a)
