"""The lawn chair film: python make.py plan | python make.py en. 60 pictures a second; sounds and captions come from ../smokey/make.py."""
import sys,json,subprocess,pathlib,importlib.util,numpy as np,soundfile as sf,librosa
H=pathlib.Path(__file__).parent;q=importlib.util.spec_from_file_location("base",H.parent/"smokey/make.py");M=importlib.util.module_from_spec(q);q.loader.exec_module(M);M.H=H
OUT=H.parent.parent/"out/chair";SR=48000;FPS=60;fx0,nm,bp,nz,tt=M.fx,M.nm,M.bp,M.nz,M.tt
ORDER="hook yard plan snap up cold radio desk see shoot drop wires law give museum".split()
SAME={"hook2":"hook","mock":"yard","address":"desk","end":"give"}                                # lines that play inside another shot
def plan(L="en"):
    T=json.load(open(OUT/L/"words.json"));t=0.;st={};W=[];ln={};G={n:[] for n in ORDER}
    for l in T:
        n=l["shot"];s=SAME.get(n,n);st.setdefault(s,t);ln[n]=(t,l["len"]);w=[(t+a,x) for a,x in l["words"]];W+=[(a,x,s) for a,x in w];G[s]+=w
        if n=="drop": st[n]=[a for a,x in w if x=="then"][0]-.04          # the first half of the line belongs to the shooting
        if n=="end": st["museum"]=[a for a,x in w if x=="Now"][0]-.04
        t+=l["len"]+l["gap"]
    k=[round(st[n]*FPS) for n in ORDER]+[round(t*FPS)];return {n:(a,b) for n,a,b in zip(ORDER,k,k[1:])},W,ln,G,k[-1]
def fx(n,d):
    x=tt(d);e=np.minimum(1,x*40)*np.minimum(1,(d-x)*14)
    if n=="burst": return nm(nm(bp(nz(d),300,9000))*np.exp(-x*55)+.5*np.sin(2*np.pi*(150*x+1.2*(1-np.exp(-x*60))))*np.exp(-x*24))
    if n=="snap": return nm(nm(bp(nz(d),900,9000))*np.exp(-x*60)+.8*np.sin(2*np.pi*(120*x+3*(1-np.exp(-x*35))))*np.exp(-x*12))
    if n=="creak": f=190+110*(x/d)+25*np.sin(2*np.pi*7*x);return nm(bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(np.sin(2*np.pi*19*x)>-.2),250,2600)*e)
    if n=="wind": return nm(bp(nz(d),150,900)*(1+.5*np.sin(2*np.pi*.7*x)+.3*np.sin(2*np.pi*1.9*x+1))*e)
    if n=="jet": return nm((bp(nz(d),90,1600)+.5*bp(nz(d),2200,5200))*np.sin(np.pi*x/d)**2.2)
    if n=="zap": return nm(bp(nz(d),800,9000)*(np.sin(2*np.pi*60*x)>.1)*np.exp(-x*3.2)+.6*np.sign(np.sin(2*np.pi*118*x))*np.exp(-x*4))
    if n=="down": return nm(np.sin(2*np.pi*np.cumsum(300*np.exp(-x*2.6)+30)/SR)*np.exp(-x*1.6)*e)
    if n=="fall": return nm(np.sin(2*np.pi*np.cumsum(1900*np.exp(-x*1.3)+180)/SR)*e*np.exp(-x*.6))
    if n=="static": return nm(bp(nz(d),1200,5200)*(.5+.5*np.sign(np.sin(2*np.pi*13*x+3*np.sin(9*x))))*e)
    if n=="shiver": return nm(bp(nz(d),2500,8000)*(((x*17)%1)<.22)*e)
    if n=="bird": return nm(np.sin(2*np.pi*np.cumsum(3100+900*np.sin(2*np.pi*11*x))/SR)*(((x*3.1)%1)<.35)*e)
    if n=="shutter": return fx0("click",d)
    return fx0(n,d)
def music(T,K):
    """Sunny whistle and ukulele at home; wide and tense in the sky; sneaky on the ground; everything together for the last line."""
    B=60/126;y=np.zeros(int((T+2)*SR));hz=lambda m:440*2**((m-69)/12);sec=lambda n:K[n][0]/FPS
    def put(a,s,v):
        i=int(a*SR)
        if 0<=i<len(y): y[i:i+len(s)]+=v*s[:len(y)-i]
    def bass(m,d): x=tt(d);p=2*np.pi*hz(m)*x;return np.tanh(1.8*(np.sin(p)+.35*np.sin(2*p)))*np.minimum(1,x*200)*np.exp(-x*4)*np.minimum(1,(d-x)*60)
    def uke(m,d=.35): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*h*x)*np.exp(-x*(9+5*h))/h**.9 for h in range(1,7))
    def whis(m,d): x=tt(d);v=1+.012*np.sin(2*np.pi*5.5*x)*np.minimum(1,x*4);return np.sin(2*np.pi*hz(m)*np.cumsum(v)/SR)*np.minimum(1,x*30)*np.minimum(1,(d-x)*18)
    def pad(m,d): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*c*x)+.3*np.sin(4*np.pi*hz(m)*c*x) for c in(.996,1,1.005))/3*np.minimum(1,x*3)*np.minimum(1,(d-x)*4)
    x=tt(.35);kick=np.sin(2*np.pi*(48*x+2.4*(1-np.exp(-x*30))))*np.exp(-x*10);x=tt(.2);clap=nm(bp(nz(.2),900,5000))*np.exp(-x*22);x=tt(.05);hat=nm(bp(nz(.05),6000,15000))*np.exp(-x*80)
    ch=[(48,[60,64,67]),(45,[57,60,64]),(41,[57,60,65]),(43,[59,62,67])];mel=[79,0,76,79,84,0,81,79,76,0,74,76,72,0,0,74,77,0,76,77,81,0,79,77,74,0,76,74,71,0,74,0]
    quiet=[(sec("hook")+3.5,sec("yard")),(sec("snap")+.3,sec("up")),(sec("desk")+.8,sec("see")),(sec("see")+3.62,sec("shoot")),(sec("drop")+.2,sec("wires")),(sec("wires")+1.7,sec("law")),(sec("law")+1.75,sec("give"))]   # the band stops for every joke
    for i in range(int(T/(B/2))+1):
        a=i*B/2;bar=(i//8)%4;r,c=ch[bar]
        if any(p<=a<q for p,q in quiet): continue
        home=sec("yard")<=a<sec("up") or a>=sec("give");sky=a<sec("yard") or sec("up")<=a<sec("wires")
        if home:
            put(a,bass(r if i%4==0 else r+7,B*.4),.5 if i%2==0 else 0)
            if i%2: [put(a+.012*j,uke(m+12),.17) for j,m in enumerate(c)]
            if mel[i%32]: put(a,whis(mel[i%32],B*.48),.2)
            if i%4==0: put(a,kick,.75)
            if i%4==2: put(a,clap,.3)
            put(a+B/4,hat,.12)
        elif sky:
            m=[45,41,48,43][bar];put(a,bass(m+(12 if i%4==3 else 0),B*.42),.5);put(a,uke([69,72,76,81,76,72,79,76][i%8]-[0,4,0,2][bar],.3),.2)
            if i%2==0: put(a,kick,.9)
            if i%4==2: put(a,clap,.4)
            put(a+B/4,hat,.16)
            if i%8==0: [put(a,pad(n+12,B*4),.1) for n in[[57,60,64],[53,57,60],[60,64,67],[55,59,62]][bar]]
        else:
            m=[40,40,45,43][bar]
            if i%8 in(0,3,4,6): put(a,bass(m+[0,0,0,3,7,0,6,0][i%8],B*.36),.55)
            if i%4==2: put(a,uke(m+36,.18),.3);put(a,uke(m+39,.18),.24)
            if i%2: put(a,hat,.15)
            if i%8==4: put(a,clap,.22)
    return nm(y[:int(T*SR)])
def sound(L,K,ln,total):
    T=total/FPS;N=int(T*SR);v=np.zeros(N);s=np.zeros(N+4*SR);sec=lambda n:K[n][0]/FPS;dur=lambda n:(K[n][1]-K[n][0])/FPS
    for n,(a,_) in ln.items(): y=librosa.load(OUT/L/f"{n}.wav",sr=SR)[0];i=int(a*SR);v[i:i+len(y)]+=y[:N-i]
    def put(t,n,d,g): y=fx(n,d);i=max(0,int(t*SR));s[i:i+len(y)]+=g*y[:len(s)-i]
    def at(n,u,k,d,g):
        if u<dur(n): put(sec(n)+u,k,d,g)
    for a,b in(("hook","yard"),("up","desk"),("see","wires")): put(sec(a),"wind",sec(b)-sec(a),.24)
    at("hook",0,"jet",1.9,.6);at("hook",.1,"whoosh",.8,.35);at("hook",.55,"pop",.14,.45);at("hook",.95,"pop",.14,.45);at("hook",1.25,"whoosh",.5,.45);at("hook",1.95,"paper",.16,.55);at("hook",2.1,"whoosh",.8,.4);at("hook",2.72,"pop",.14,.3);at("hook",3.2,"whoosh",.5,.35);at("hook",3.55,"scratch",.35,.4)
    put(sec("yard"),"scratch",.35,.4);put(sec("yard"),"bird",dur("yard"),.06);at("yard",.45,"whoosh",1.0,.3);at("yard",1.15,"pop",.14,.35);at("yard",2.5,"chime",.9,.2);at("yard",2.8,"whoosh",.4,.4)
    for u in(3.05,3.3,3.56,3.82,4.08): at("yard",u,"pop",.12,.2)
    at("yard",5.35,"whoosh",.4,.35);at("yard",5.5,"pop",.14,.35)
    at("plan",.82,"stamp",.25,.6);at("plan",1.44,"creak",.25,.25);at("plan",1.66,"stamp",.25,.6)
    at("snap",0,"creak",.36,.45);at("snap",.36,"snap",.5,1.);at("snap",.4,"whoosh",.8,.7);at("up",0,"riser",dur("up"),.35);at("up",.1,"whoosh",1.4,.5)
    for u in(.44,1.26,2.08): at("up",u,"stamp",.2,.4)
    at("cold",0,"shiver",1.4,.22);at("cold",.62,"snap",.3,.4);at("cold",.66,"fall",.9,.22);at("cold",1.05,"whoosh",.5,.35);at("cold",1.75,"jet",1.7,.75);at("cold",2.5,"pop",.14,.4)
    at("radio",.3,"click",.2,.55);at("radio",.4,"static",.3,.2);at("radio",.95,"static",.5,.12);at("radio",1.98,"pop",.14,.35);at("radio",dur("radio")-.2,"static",.2,.2);put(sec("desk"),"static",.25,.16);at("desk",.86,"cricket",.7,.16);at("desk",1.28,"pop",.14,.3)
    at("see",.75,"creak",2.9,.3);at("see",.8,"riser",2.9,.32);at("see",3.72,"snap",.4,.6);at("see",3.72,"burst",.4,1.1);at("see",4.02,"chime",.6,.25)
    at("shoot",.12,"whoosh",.25,.4);at("shoot",.22,"click",.2,.6)
    for u in(.62,.80,.95,1.09,1.22,1.34,1.45): at("shoot",u,"burst",.3,.75)
    at("drop",.14,"pop",.14,.4);at("drop",.28,"fall",1.1,.36)
    at("wires",0,"fall",.6,.3);at("wires",.62,"zap",1.0,.9);at("wires",.62,"boom",.8,.8);at("wires",.7,"creak",.7,.2);at("wires",1.62,"zap",.4,.6)
    for i in range(7): at("wires",1.72+.09*i,"stamp",.2,.4)
    at("wires",1.76,"down",1.2,.6);at("law",.5,"stamp",.35,.8);at("law",1.8,"pop",.14,.45);at("law",1.98,"chime",.6,.16)
    for i in range(7): at("law",1.15+.09*i,"paper",.16,.4)
    at("give",.42,"scratch",.3,.35);at("give",1.0,"pop",.14,.45);at("museum",0,"whoosh",.5,.35);at("museum",.62,"stamp",.25,.8);at("museum",.72,"pop",.14,.45)
    def rms(x): b=x[:len(x)//2400*2400].reshape(-1,2400);r=np.sqrt((b**2).mean(1));return np.sqrt((r[r>r.max()*.06]**2).mean())
    m=music(T,K);s=s[:N];R=rms(v);m*=.16*R/rms(m);s*=.5*R/rms(s);cap=.7*np.abs(v).max();s=cap*np.tanh(s/cap);mix=v+s+m;sf.write(OUT/L/"raw.wav",mix/max(1,np.abs(mix).max()/.95),SR)
def make(L="en"):
    K,W,ln,G,total=plan(L);D=OUT/L;ev,ts=M.captions(W,total/FPS,L);a,b=K["up"]
    sc=lambda e:float(e.split(",")[1][5:])+60*int(e.split(",")[1][2:4]);inn=lambda e,n,u=0:K[n][0]/FPS-.05+u<=sc(e)<K[n][1]/FPS-.05
    where=lambda e:"540,260" if inn(e,"plan") else "540,1010" if sc(e)<1.6 else "540,850" if inn(e,"shoot",.7) else "540,1470" if inn(e,"shoot") else "540,500" if inn(e,"museum") else "540,1345"    # never on a face
    ev=[e.replace(",,{\\fscx90",f",,{{\\pos({where(e)})\\fscx90") for e in ev if not inn(e,"up")]
    def hold(e):                                                 # a caption never starts before the cut it belongs to
        q=sc(e);c=[x/FPS for x,_ in K.values() if 0<x/FPS-q<.06];return e.replace(ts(q),ts(c[0]+.01),1) if c else e
    ev=[hold(e) for e in ev]
    step=[(.0,0),(.44,1000),(1.26,5000),(2.08,16000)]           # the altitude lands on every number he says; it replaces the captions here
    for f in range(a,b):
        x=(f-a)/FPS;i=max(k for k,(p,_) in enumerate(step) if p<=x);(p,v)=step[i];n=step[i+1] if i<3 else None
        if n: k=max(0,(x-n[0]+.36)/.36) if i else x/n[0];v=int(v+(n[1]-v)*k**2)//10*10
        big=int(190+34*np.exp(-9*(x-p))) if i else 190;j=int(4*np.sin(f*1.3)) if i<3 else 0;t=f/FPS
        for st,y,z in(("Num",300,f"{{\\fs{big}}}{v:,}"),("Unit",440,"FEET")): ev.append(f"Dialogue: 0,{ts(t)},{ts(t+1/FPS)},{st},,0,0,0,,{{\\pos({540+j},{y})}}{z}")
    (D/"subs.ass").write_text(M.HEAD+"\n".join(ev)+"\n")
    sound(L,K,ln,total)
    subprocess.run(["ffmpeg","-y","-v","error","-i",D/"raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=9,volume=2.2dB,alimiter=limit=0.84:level=false","-ar",str(SR),D/"mix.wav"],check=True)
    shots=H/"out/chair/shots";args=[];flt=[]
    for i,n in enumerate(ORDER): args+=["-i",next(shots.glob(f"[0-9][0-9]_{n}.mp4"))];flt.append(f"[{i}:v]trim=end_frame={K[n][1]-K[n][0]},setpts=PTS-STARTPTS[v{i}]")
    flt.append("".join(f"[v{i}]" for i in range(len(ORDER)))+f"concat=n={len(ORDER)}:v=1[c];[c]subtitles={D/'subs.ass'}:fontsdir={H.parent.parent/'assets'},format=yuv420p[o]")
    out=OUT/f"chair_{L}.mp4";subprocess.run(["ffmpeg","-y","-v","error",*map(str,args),"-i",str(D/"mix.wav"),"-filter_complex",";".join(flt),"-map","[o]","-map",f"{len(ORDER)}:a","-c:v","libx264","-crf","17","-preset","fast","-r",str(FPS),"-c:a","aac","-b:a","256k","-shortest","-movflags","+faststart",str(out)],check=True);print(out,total/FPS)
if sys.argv[1]=="snd":
    K,W,ln,G,total=plan();sound("en",K,ln,total)
elif sys.argv[1]=="plan":
    K,W,ln,G,total=plan();(H/"chair_timing.txt").write_text("".join(f"{n:8} {(K[n][1]-K[n][0])/FPS+.034:.3f} 1\n" for n in ORDER))
    for n in ORDER: print(n,round((K[n][1]-K[n][0])/FPS,2)," ".join(f"{x}@{t-K[n][0]/FPS:.2f}" for t,x in G.get(n,[])))
else: make(sys.argv[1])
