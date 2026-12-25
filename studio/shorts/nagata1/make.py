"""Cuts "The secret two men kept": python make.py [half]   (needs out/voice/*.wav and the rendered shots)
Lays voice, music and effects, burns captions and evidence stamps, joins the shots."""
import sys,json,re,subprocess,pathlib,numpy as np,soundfile as sf,librosa
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=pathlib.Path(__file__).resolve().parent;OUT=H/"out";SR=48000;FPS=30;FONT=H/"assets/ArchivoBlack-Regular.ttf"
SH=[(l.split()[0],round(float(l.split()[1])*FPS)) for l in open(H/"nagata1_timing.txt") if l.strip() and l[0]!="#"]
K={};f=0
for n,c in SH: K[n]=(f,f+c);f+=c
TOTAL=f;T=TOTAL/FPS;at=lambda n,d=0.:K[n][0]/FPS+d;dur=lambda n:(K[n][1]-K[n][0])/FPS
# ---------------------------------------------------------------- words
LINES=json.load(open(H/"voice/words.json"));W=[];LN=[];t=0.
for l in LINES:
    LN.append((l["shot"],t,l["len"]));W+=[(t+a,x,t+l["len"]) for a,x in l["words"]];t+=l["len"]+l["gap"]
HOT={"forklift":"FORKLIFT","trust":"TRUST"}   # single words that get the gold
KEEP={"Trust","GReddy","Toyota","Mitsubishi","GT-R","Supra","British","Kazuhiko","Nagata","Kazuhiko Nagata"}
def captions():
    """one or two words at a time; None = the picture itself carries the word (SECRET, TOP SECRET, PART 2)"""
    R=[];i=0;w=[x[1] for x in W];pure=lambda s:re.sub(r"[.,:?]","",s)
    SP=[("nineteen ninety-one,","1991",1),("a secret.",None,0),("Top Secret.",None,0),("part two.",None,0),("by day,","BY DAY",1),("By night,","BY NIGHT",1),("gold Supra","GOLD SUPRA",1),("Toyota dealership","Toyota dealership",0)]
    while i<len(W):
        for s,show,hot in SP:
            k=len(s.split())
            if " ".join(w[i:i+k])==s: break
        else:
            k=1;p=pure(w[i])
            nxt=[" ".join(w[i+1:i+1+len(s.split())])==s for s,_,_ in SP]
            if not re.search(r"[.,:?]$",w[i]) and i+1<len(W) and W[i+1][2]==W[i][2] and not any(nxt) and p.lower() not in HOT and pure(w[i+1]).lower() not in HOT and len(p)+len(pure(w[i+1]))<=14: k=2
            hot=p.lower() in HOT and k==1;show=HOT[p.lower()] if hot else " ".join(q if q in KEEP else q.lower() for q in map(pure,w[i:i+k]))
        R.append([W[i][0],W[i+k-1][2],show,hot]);i+=k
    for a,b in zip(R,R[1:]): a[1]=min(a[1],b[0])
    R[-1][1]=T;return R
ts=lambda s:f"{int(s//3600)}:{int(s//60)%60:02d}:{s%60:05.2f}"
HEAD="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,Archivo Black,84,&H00FFFFFF,&H0,&H00181018,&H80000000,0,0,0,0,100,100,0,0,1,9,3,5,70,70,0,1
Style: Hot,Archivo Black,118,&H0032B7FF,&H0,&H00181018,&H80000000,0,0,0,0,100,100,0,0,1,11,4,5,50,50,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def ass():
    ev=[]
    for a,b,s,hot in captions():
        if not s: continue
        ev.append(f"Dialogue: 1,{ts(max(0,a-.03))},{ts(b-.02)},{'Hot' if hot else 'Cap'},,0,0,0,,{{\\pos(540,1345)\\fscx{80 if hot else 92}\\fscy{80 if hot else 92}\\t(0,{90 if hot else 60},\\fscx100\\fscy100)}}{s}")
    (OUT/"subs.ass").write_text(HEAD+"\n".join(ev)+"\n")
def srt(p):
    g=lambda x:f"{int(x//3600):02}:{int(x//60%60):02}:{int(x%60):02},{int(round(x%1*1000))%1000:03}";o=[];i=0;n=0
    while i<len(W):                                        # whole phrases, for the upload
        j=i
        while j+1<len(W) and not re.search(r"[.,:?]$",W[j][1]) and j-i<6: j+=1
        if j+1<len(W) and re.search(r"[.,:?]$",W[j+1][1]) and not re.search(r"[.,:?]$",W[j][1]): j+=1   # no lone word on the next line
        b=W[j+1][0] if j+1<len(W) and W[j+1][2]==W[j][2] else W[j][2]
        n+=1;o.append(f"{n}\n{g(W[i][0])} --> {g(b)}\n{' '.join(x[1] for x in W[i:j+1]).replace('nineteen ninety-one','1991')}\n");i=j+1
    p.write_text("\n".join(o))
# ---------------------------------------------------------------- stamps: how sure we are of what is on screen
STAMPS=[("REENACTMENT",.45,3.35),("HIS WORDS",3.75,5.85),("REENACTMENT",8.6,11.9),("HIS WORDS",12.3,18.3),("DISPUTED",21.35,23.45),("HIS WORDS",33.5,35.7),("REENACTMENT",37.45,40.2),("HIS WORDS",40.5,45.0),("HIS WORDS",52.15,54.6),("ON RECORD",56.15,58.2),("REENACTMENT",66.6,67.75)]
COL={"REENACTMENT":(232,236,246),"HIS WORDS":(255,190,70),"DISPUTED":(255,96,80),"ON RECORD":(96,224,150)}
def stamp(s):
    f=ImageFont.truetype(str(FONT),46);b=f.getbbox(s);w,h=b[2]-b[0]+64,96;im=Image.new("RGBA",(w+60,h+110),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((30,50,30+w,50+h),14,fill=(20,18,30,205),outline=COL[s]+(255,),width=7);d.text((30+32-b[0],50+(h-(b[3]-b[1]))/2-b[1]),s,font=f,fill=COL[s]+(255,));im=im.rotate(4,resample=Image.BICUBIC);p=OUT/f"stamp_{s.replace(' ','_')}.png";im.save(p);return p
# ---------------------------------------------------------------- sound
rng=np.random.default_rng(4);tt=lambda d:np.arange(max(1,int(d*SR)))/SR;nm=lambda x:x/max(1e-9,np.abs(x).max());nz=lambda d:rng.standard_normal(max(1,int(d*SR)))
def bp(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4),len(x))
def fade(y,a=.08,b=.15): x=np.arange(len(y))/SR;d=len(y)/SR;return y*np.minimum(1,x/a)*np.minimum(1,np.maximum(0,d-x)/b)
def engine(d,r0,r1,curve=1.,cyl=6):
    x=tt(d);r=r0+(r1-r0)*(x/d)**curve;f=r*1000/60*cyl/2*(1+.012*bp(nz(d),1,12)/.05*.1);p=2*np.pi*np.cumsum(f)/SR
    y=sum(a*np.sin(h*p+q) for h,a,q in((.5,.7,0),(1,1,.4),(1.5,.45,1),(2,.55,2),(3,.35,.7),(4,.22,1.3)));y=np.tanh(1.8*y+.25*bp(nz(d),80,900)/.1*.3);return nm(bp(y,60,3000))
ENG=1.35   # loudness of the real engine
real=lambda n:nm(librosa.load(H/"sound"/f"rb26_{n}.flac",sr=SR)[0])   # a real RB26, see sound/CREDITS.md
def fx(n,d):
    x=tt(d);e=np.minimum(1,x*40)*np.minimum(1,(d-x)*14);ex=np.exp
    if n=="whoosh": return nm(bp(nz(d),250,2800)*np.sin(np.pi*x/d)**2)
    if n=="boom": return nm(np.sin(2*np.pi*(44*x+2.2*(1-ex(-x*22))))*ex(-x*4.5)+.4*nm(bp(nz(d),100,1500))*ex(-x*25))
    if n=="low": return nm(np.sin(2*np.pi*(38*x+1.4*(1-ex(-x*14))))*ex(-x*2.6))
    if n=="thud": return nm(np.sin(2*np.pi*(85*x+1.2*(1-ex(-x*40))))*ex(-x*16)+.5*nm(bp(nz(d),200,2500))*ex(-x*45))
    if n=="paper": return nm(bp(nz(d),1500,8000)*np.sin(np.pi*np.minimum(1,x/d))**.7*(1+.6*np.sin(60*x))*ex(-x*4))
    if n=="click": return nm(bp(nz(d),1200,9000)*(ex(-x*120)+.8*np.where(x>.06,ex(-np.maximum(x-.06,0)*110),0)))
    if n=="clunk": return nm(sum(a*np.sin(2*np.pi*f*x)*ex(-x*k) for f,a,k in((140,1,18),(420,.5,26),(910,.3,40)))+.7*nm(bp(nz(d),300,5000))*ex(-x*60))
    if n=="clang": return nm(sum(a*np.sin(2*np.pi*f*x)*ex(-x*k) for f,a,k in((410,1,9),(1023,.8,11),(1987,.6,14),(2790,.4,18)))+.4*nm(bp(nz(d),400,6000))*ex(-x*50))
    if n=="ratchet": return nm(sum(np.where(x>q,bp(nz(d),2000,9000)*ex(-np.maximum(x-q,0)*260),0) for q in np.arange(0,d-.02,.034))*e)
    if n=="card": return nm(bp(nz(d),160,1400)*ex(-x*34)+.35*nm(bp(nz(d),1500,6000))*ex(-x*60))
    if n=="tape": return nm(bp(nz(d),1800,9000)*(1+.7*np.sin(2*np.pi*90*x))*np.sin(np.pi*x/d)**.5)
    if n=="riser": return nm(bp(nz(d),300,5000)*(x/d)**2.5+.6*np.sin(2*np.pi*(90*x+70*x*x/d))*(x/d)**2)
    if n=="shutter": return nm((bp(nz(d),200,3500)*(.35+.65*(np.sin(2*np.pi*(17*x+9*x*x))>.55))+.4*np.sin(2*np.pi*62*x))*e)
    if n=="blind": return nm(bp(nz(d),1200,7500)*(np.sin(2*np.pi*(15*x+4*x*x))>.2)*e)
    if n=="cloth": return nm(bp(nz(d),200,3800)*np.sin(np.pi*x/d)**1.5*(1+.5*np.sin(2*np.pi*13*x)))
    if n=="hydro": return nm((np.sin(2*np.pi*np.cumsum(210+90*x/d)/SR)+.4*np.sin(4*np.pi*np.cumsum(210+90*x/d)/SR)+.25*nm(bp(nz(d),300,2500)))*e)
    if n=="spark": return nm(bp(nz(d),2500,12000)*(rng.random(len(x))>.993).astype(float).cumsum()%2*ex(-x*9))
    if n=="step": return nm(bp(nz(d),120,1800)*ex(-x*48))
    if n=="bell": return nm(sum(a*np.sin(2*np.pi*f*x)*ex(-x*k) for f,a,k in((523,1,2.2),(1047,.5,3),(1568,.3,4),(2093,.15,5))))
    raise KeyError(n)
def amb(kind,d):
    x=tt(d)
    if kind=="room": return nm(bp(nz(d),60,420))
    if kind=="farm":
        y=.5*nm(bp(nz(d),250,1400)*(1+.4*np.sin(2*np.pi*.4*x)))
        for q in np.arange(.3,d-.3,.83): f0=3100+500*np.sin(q*7);i=int(q*SR);z=tt(.16);b=np.sin(2*np.pi*(f0*z+1500*np.sin(38*z)/38))*np.sin(np.pi*z/.16)**2;y[i:i+len(b)]+=.22*b[:len(y)-i]
        return nm(y)
    if kind=="shop": return nm(bp(nz(d),80,700)+.15*np.sin(2*np.pi*100*x)*.05)
    if kind=="night": return nm(.6*nm(bp(nz(d),60,300))+.16*np.sin(2*np.pi*4100*x)*(np.sin(2*np.pi*26*x)>0)*(((x*1.7)%1)<.35))
def music():
    """A minor, 104 beats. Sparse for the secret, light on the farm, a machine beat at Trust, nothing when the lamps go out, wide for 1991, almost nothing for the last line."""
    B=60/104;y=np.zeros(int((T+3)*SR));hz=lambda m:440*2**((m-69)/12)
    def put(a,s,v):
        i=int(a*SR)
        if 0<=i<len(y): y[i:i+len(s)]+=v*s[:len(y)-i]
    def bass(m,d): x=tt(d);p=2*np.pi*hz(m)*x;return np.tanh(1.9*(np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p)))*np.minimum(1,x*150)*np.exp(-x*3)*np.minimum(1,(d-x)*50)
    def pluck(m,d=.5,b=1.1): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*h*x)*np.exp(-x*(6+5*h))/h**b for h in range(1,6))
    def pad(m,d): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*c*x)+.25*np.sin(4*np.pi*hz(m)*c*x) for c in(.996,1,1.005))/3*np.minimum(1,x*2.5)*np.minimum(1,(d-x)*2.5)
    x=tt(.35);kick=np.sin(2*np.pi*(46*x+2.4*(1-np.exp(-x*30))))*np.exp(-x*10);x=tt(.2);snap=nm(bp(nz(.2),1100,5000))*np.exp(-x*24);x=tt(.05);hat=nm(bp(nz(.05),6500,15000))*np.exp(-x*85);x=tt(.12);tick=np.sin(2*np.pi*1900*x)*np.exp(-x*70)
    SEC=[(0,"dark"),(at("farm"),"farm"),(at("dealership"),"work"),(at("after"),"night"),(at("stop",.42),"none"),(at("notice"),"dark"),(at("handover"),"tense"),(at("double"),"work"),(at("double",1.75),"night"),(at("know",.86),"dark"),(at("name",2.3),"none"),(at("name",3.85),"big"),(at("gtr"),"farm"),(at("supra"),"big"),(at("map",1.5),"none"),(at("teaser"),"last"),(T+1,"none")]
    n=int(T/(B/2))+1
    for i in range(n):
        a=i*B/2;s=[k for q,k in SEC if q<=a+.01][-1];bar=(i//8)%4;root=[33,29,36,31][bar];ch=[[57,60,64],[57,60,65],[55,60,64],[55,59,62]][bar]
        if s=="none": continue
        if i%8==0 and s!="last":
            for m in ch: put(a,pad(m,B*4.2),{"dark":.10,"farm":.09,"work":.07,"night":.09,"tense":.11,"big":.15}[s])
        if s in("dark","tense"):
            if i%8==0: put(a,bass(root,B*1.6),.45)
            put(a,tick,.10 if i%2 else .16)
            if s=="tense" and i%2==0: put(a,kick,.6);put(a,bass(root,B*.45),.4)
        elif s=="farm":
            put(a,pluck([69,72,76,72,74,72,69,67][i%8]-(2 if bar==3 else 0),.6),.26)
            if i%4==0: put(a,bass(root+12,B*.9),.38);put(a,kick,.45)
            if i%4==2: put(a,snap,.16)
        elif s in("work","night"):
            put(a,bass(root+(12 if i%4==3 else 0),B*.42),.5)
            if i%2==0: put(a,kick,.75)
            if i%4==2: put(a,snap,.3)
            put(a+B/4,hat,.13)
            put(a,pluck([69,64,69,72,71,69,64,62][i%8]+(12 if s=="night" else 0),.3),.17)
        elif s=="big":
            put(a,bass(root+(12 if i%4==3 else 0),B*.45),.58);put(a,pluck(ch[i%3]+12,.45,.9),.26)
            if i%2==0: put(a,kick,.95)
            if i%4==2: put(a,snap,.42)
            put(a+B/4,hat,.18)
    y=y[:int(T*SR)];d=T-at("teaser");i=int(at("teaser")*SR);z=pad(33,d+.6)[:len(y)-i]+.5*pad(40,d+.6)[:len(y)-i];y[i:i+len(z)]+=.32*z;return nm(y)
def sound():
    N=int(T*SR);v=np.zeros(N);s=np.zeros(N+4*SR)
    for n,a,_ in LN: y=librosa.load(OUT/"voice"/f"{n}.wav",sr=SR)[0];i=int(a*SR);v[i:i+len(y)]+=y[:N-i]
    def put(t,y,g): i=max(0,int(t*SR));s[i:i+len(y)]+=g*y[:max(0,len(s)-i)]
    P=lambda n,d,g,k,l=.4: put(at(n,d),fx(k,l),g)
    for n,k,g in [("open","room",.05),("catch","shop",.05),("farm","farm",.13),("fork","farm",.09),("dealer","farm",.12),("school","farm",.09),("gate","farm",.10),("dealership","shop",.09),("trust","shop",.08),("boxes","shop",.07),("after","night",.08),("stop","night",.07),("office","room",.07),("handover","shop",.06),("own","night",.07),("blind","room",.06),("know","room",.06),("court","room",.10)]: put(at(n),fade(amb(k,dur(n)+.1)),g)
    P("open",0,.42,"paper",.7);P("open",.62,.35,"thud",.2);P("open",2.72,.75,"low",1.5);P("open",4.0,.16,"whoosh",.6)
    for q in np.arange(.1,2.1,.31): P("catch",q,.18,"step",.09)
    P("catch",1.9,.25,"click",.15)
    for q in(.3,.8,1.3,1.8): P("farm",q,.20,"ratchet",.16)
    P("farm",2.92,.35,"click",.15);P("farm",3.3,.35,"clunk",.25)
    put(at("fork"),fade(engine(dur("fork")+.1,1.0,1.35,1,4)),.17);P("fork",.35,.16,"hydro",2.0);P("fork",.9,.24,"clang",.5);P("fork",2.36,.36,"clunk",.3)
    for q in np.arange(.05,1.2,.24): P("dealer",q,.16,"step",.09)
    P("dealer",1.24,.32,"clunk",.25);P("dealer",1.6,.20,"ratchet",.3);P("dealer",2.0,.20,"ratchet",.3)
    put(at("school"),fade(engine(1.35,3.4,1.1,.7,4),.05,.3),.26);P("school",.95,.15,"tape",.25);put(at("school",1.3),fade(engine(1.2,1.0,.9,1,4)),.13)
    P("gate",0,.16,"tape",.9);P("gate",1.02,.48,"clang",.8)
    P("dealership",.3,.16,"whoosh",.3)
    for q in(.95,1.25): P("dealership",q,.18,"ratchet",.18)
    P("trust",0,.18,"whoosh",.45)
    for q in np.arange(.05,1.3,.28): P("trust",q,.15,"step",.09)
    for k in range(4): P("boxes",k*.5-.06+.0,.42,"card",.14);P("boxes",k*.5+.42,.26,"tape",.1)
    for k in range(4): P("after",k*.44,.26,"ratchet",.14)
    put(at("after"),fade(engine(dur("after"),1.2,3.0,2.2)),.13)
    for q in(.42,.98,1.98): P("stop",q,.55,"clunk",.3)
    P("notice",.5,.45,"thud",.2);P("notice",.05,.32,"paper",.5);P("office",.0,.20,"low",1.2);P("office",1.5,.2,"thud",.2)
    P("handover",.15,.22,"tape",.45);P("handover",.78,.30,"clang",.35)
    for k in range(3): P("own",k*.4+.05,.22,"ratchet",.14)
    for q in np.arange(0,1.3,.13): P("own",q,.09,"click",.08)
    P("blind",.68,.32,"blind",.8);P("blind",1.55,.34,"clunk",.25)
    P("double",.45,.42,"card",.16);P("double",1.42,.42,"whoosh",.7)
    for q in(2.3,2.75,3.2): P("double",q,.22,"ratchet",.15)
    P("know",.86,.62,"clunk",.35);P("know",.87,.32,"low",1.0)
    P("name",.9,.24,"riser",1.82);P("name",2.75,.38,"boom",1.0);P("name",3.85,.42,"shutter",.95);P("name",4.75,.48,"clunk",.3);P("name",4.2,.22,"bell",1.4)
    P("gtr",.1,.25,"paper",.35);P("gtr",2.0,.18,"whoosh",.6);P("gtr",3.34,.50,"thud",.25)
    P("supra",.05,.46,"cloth",.6);P("supra",.95,.30,"click",.12);put(at("supra",.90),fade(real("rev"),.06,.5),ENG*1.05)
    P("map",.05,.30,"whoosh",1.4);P("map",1.38,.32,"thud",.2);P("court",0,.42,"thud",.35);P("court",.02,.24,"low",1.0)
    P("teaser",1.85,.36,"clunk",.25);put(at("teaser",1.80),fade(real("pull")[:int((T-at("teaser",1.80))*SR)],.08,.25),ENG*.6)
    def rms(x): b=x[:len(x)//2400*2400].reshape(-1,2400);q=np.sqrt((b**2).mean(1));return np.sqrt((q[q>q.max()*.06]**2).mean())
    m=music();s=s[:N];R=rms(v);env=np.convolve(np.abs(v),np.ones(4800)/4800,"same");duck=1-.45*np.clip(env/(.6*R),0,1)    # music and effects step back a little under every word
    m*=.24*R/rms(m);s*=.30*R/rms(s);cap=.55*np.abs(v).max();s=cap*np.tanh(s/cap);m*=duck;s*=1-.35*(1-duck)/.45
    print("music %.1f dB, effects %.1f dB against the voice"%(20*np.log10(rms(m)/R),20*np.log10(rms(s)/R)));mix=v+s+m;mix[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR));sf.write(OUT/"raw.wav",mix/max(1,np.abs(mix).max()/.95),SR);sf.write(OUT/"voice_only.wav",v/np.abs(v).max()*.9,SR)
    subprocess.run(["ffmpeg","-y","-v","error","-i",OUT/"raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=9,volume=2.0dB,alimiter=limit=0.84:level=false","-ar",str(SR),OUT/"mix.wav"],check=True)
def film(half):
    d=OUT/"nagata1"/("shots_preview" if half else "shots");args=[];flt=[];n=len(SH)
    for i,(k,c) in enumerate(SH): args+=["-i",next(d.glob(f"[0-9][0-9]_{k}.mp4"))];flt.append(f"[{i}:v]trim=end_frame={c},setpts=PTS-STARTPTS,scale=1080:1920,setsar=1[v{i}]")
    args+=["-i",OUT/"mix.wav"];flt.append("".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1[c0]")
    for j,(s,a,b) in enumerate(STAMPS):
        args+=["-loop","1","-framerate","30","-t",f"{b-a:.3f}","-i",stamp(s)];flt.append(f"[{n+1+j}:v]format=rgba,fade=in:st=0:d=0.1:alpha=1,fade=out:st={b-a-.15:.3f}:d=0.15:alpha=1,setpts=PTS+{a}/TB[s{j}]");flt.append(f"[c{j}][s{j}]overlay=x=40:y=205:eof_action=pass:enable='between(t,{a},{b})'[c{j+1}]")
    flt.append(f"[c{len(STAMPS)}]subtitles={OUT/'subs.ass'}:fontsdir={H/'assets'},format=yuv420p[o]");out=OUT/("preview.mp4" if half else "nagata_part1.mp4")
    subprocess.run(["ffmpeg","-y","-v","error",*map(str,args),"-filter_complex",";".join(flt),"-map","[o]","-map",f"{n}:a","-frames:v",str(TOTAL),"-c:v","libx264","-crf","17" if not half else "23","-preset","medium" if not half else "veryfast","-r",str(FPS),"-c:a","aac","-b:a","256k","-movflags","+faststart",str(out)],check=True);print(out,T)
if __name__=="__main__": ass();srt(OUT/"nagata_part1.srt");sound();film("half" in sys.argv)
