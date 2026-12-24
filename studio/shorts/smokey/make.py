"""Cuts one language: python make.py plan | python make.py en|es
plan writes smokey_timing.txt (every shot as long as its longest language needs); en/es mix the sound and join the picture."""
import sys,json,re,subprocess,pathlib,numpy as np,soundfile as sf,librosa
H=pathlib.Path(__file__).parent;OUT=H.parent.parent/"out/smokey";SR=48000;FPS=30
ORDER="hook blast grin arrive car burnout floor flat blue cell ask answer stare fine mad ban sneak legend prince faster".split()
FLIP=set("hook blast grin arrive car burnout floor flat blue".split())
OFF={"blast":24}   # frames skipped at the head of a shot
SPEED={"en":[(0,60),(2,100),(4,150),(5,190),(9,194)],"es":[(0,100),(2,160),(4,240),(6,310),(9,312)]}  # step -> dial, placed on the spoken numbers below
def plan(L):
    T=json.load(open(OUT/L/"words.json"));t=0.;st={};W=[];ln={}
    for l in T:
        n=l["shot"];st[n]=t;ln[n]=(t,l["len"]);w=[(t+a,x) for a,x in l["words"]];W+=[(a,x,n) for a,x in w]
        if n=="blast": st["hook"]=t;st["blast"]=[a for a,x in w if x.lower() in("almost","más")][0]-.05
        if n=="floor": st["flat"]=[a for a,x in w if x.lower().startswith(("one","doscientos"))][0]-.05
        if n=="answer": st["stare"]=t+l["len"]+.05
        if n=="sneak": st["ban"]=t;st["sneak"]=[a for a,x in w if x in("so","así")][0]-.03
        t+=l["len"]+l["gap"]
    k=[round(st[n]*FPS) for n in ORDER]+[round(t*FPS)];return {n:(a,b) for n,a,b in zip(ORDER,k,k[1:])},W,ln,k[-1]
def captions(W,total,L):
    """cap in script.json: the line cut into captions, words|words>SHOWN AS. * = yellow"""
    G=[];i=0
    for l in json.load(open(H/"script.json"))[L]["lines"]:
        for c in l[3].split("|"):
            said,_,show=c.partition(">");k=len(said.replace("*","").split());G.append((W[i][0],(show or said).replace("*","").strip().rstrip(",:").rstrip("." if "A.M" not in c else ""),"*" in c));i+=k
    assert i==len(W),(L,i,len(W))
    ts=lambda s:f"{int(s//3600)}:{int(s//60)%60:02d}:{s%60:05.2f}";ev=[]
    for i,(a,x,hot) in enumerate(G):
        b=min(G[i+1][0]-.03 if i+1<len(G) else total,a+1.05)
        ev.append(f"Dialogue: 1,{ts(max(0,a-.03))},{ts(b)},Cap,,0,0,0,,{{\\fscx90\\fscy90\\t(0,60,\\fscx100\\fscy100)}}{x}")
    return ev,ts
HEAD="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,Archivo Black,96,&H00FFFFFF,&H0,&H00181018,&H80000000,0,0,0,0,100,100,0,0,1,10,4,5,70,70,0,1
Style: Num,Archivo Black,250,&H0028D2FF,&H0,&H00181018,&H80000000,0,0,0,0,100,100,-4,0,1,14,6,5,40,40,0,1
Style: Unit,Archivo Black,84,&H00FFFFFF,&H0,&H00181018,&H80000000,0,0,0,0,100,100,4,0,1,10,4,5,40,40,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
# ---------------------------------------------------------------- sound
rng=np.random.default_rng(4);tt=lambda d:np.arange(int(d*SR))/SR;nm=lambda x:x/max(1e-9,np.abs(x).max());nz=lambda d:rng.standard_normal(int(d*SR))
def bp(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4),len(x))
def engine(d,r0,r1,curve=1.):
    """six cylinders: firing order, growl and turbo hiss. r0, r1: turns a minute / 1000"""
    x=tt(d);r=r0+(r1-r0)*(x/d)**curve;f=r*1000/60*3*(1+.012*bp(nz(d),1,12)/.05*.1);p=2*np.pi*np.cumsum(f)/SR
    y=sum(a*np.sin(h*p+q) for h,a,q in((.5,.7,0),(1,1,.4),(1.5,.45,1),(2,.55,2),(3,.35,.7),(4,.22,1.3),(6,.12,0)));y=np.tanh(1.8*y+.25*bp(nz(d),80,900)/.1*.3)
    return nm(bp(y,60,3200)+.10*np.sin(9.3*p))
def fx(n,d):
    x=tt(d);e=np.minimum(1,x*40)*np.minimum(1,(d-x)*14)
    if n=="whoosh": return nm(bp(nz(d),250,2800)*np.sin(np.pi*x/d)**2)
    if n=="boom": return nm(np.sin(2*np.pi*(44*x+2.2*(1-np.exp(-x*22))))*np.exp(-x*4.5)+.4*nm(bp(nz(d),100,1500))*np.exp(-x*25))
    if n=="pop": return nm(np.sin(2*np.pi*(320*x+520*x*x*4))*np.exp(-x*26))
    if n=="screech": return nm((np.sin(2*np.pi*np.cumsum(880+60*np.sin(2*np.pi*6*x)+90*bp(nz(d),2,30)/.05*.1)/SR)+.6*np.sin(2*np.pi*np.cumsum(1330+80*np.sin(2*np.pi*5*x+1))/SR)+.9*nm(bp(nz(d),700,3000)))*e)
    if n=="siren": f=np.where((x*1.7)%1<.5,960,770);p=2*np.pi*np.cumsum(f)/SR;return nm(bp(np.tanh(2*np.sin(p)),400,3500)*e)
    if n=="clang": return nm(sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,a,k in((210,1,5),(523,.8,6),(1187,.6,7),(1790,.4,9),(2630,.3,12)))+.6*nm(bp(nz(d),200,4000))*np.exp(-x*30))
    if n=="stamp": return nm(np.sin(2*np.pi*(85*x+1.2*(1-np.exp(-x*40))))*np.exp(-x*16)+.6*nm(bp(nz(d),300,3500))*np.exp(-x*45))
    if n=="paper": return nm(bp(nz(d),1500,8000)*np.exp(-x*14)*(1+.6*np.sin(60*x)))
    if n=="click": return nm(bp(nz(d),1200,9000)*(np.exp(-x*120)+.8*np.where(x>.06,np.exp(-np.maximum(x-.06,0)*110),0)))
    if n=="coins": return nm(sum(np.where(x>q,np.sin(2*np.pi*f*x)*np.exp(-np.maximum(x-q,0)*20),0) for q,f in zip([0,.05,.13,.19,.28,.36,.47,.55],[3100,3700,2900,4100,3400,3900,3250,4300])))
    if n=="chime": return nm(sum(np.where(x>i*.05,np.sin(2*np.pi*f*x)*np.exp(-np.maximum(x-i*.05,0)*5),0) for i,f in enumerate([784,988,1175,1568,1976])))
    if n=="crowd": return nm(sum(bp(nz(d),f*.9,f*1.1)*(1+.5*np.sin(2*np.pi*(3+i)*x+i)) for i,f in enumerate([420,560,760,1050,1500,2100]))*e*np.exp(-x*.8))
    if n=="cricket": return nm(np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*28*x)>0)*(((x*2.6)%1)<.4))
    if n=="scratch": return nm(bp(nz(d),500,5000)*np.sin(np.pi*x/d)*(1+np.sin(2*np.pi*(14*x+30*x*x))))
    if n=="riser": return nm(bp(nz(d),400,6000)*(x/d)**2.5+.5*np.sin(2*np.pi*(180*x+160*x*x/d))*(x/d)**2)
    raise KeyError(n)
def music(T,K):
    """Dark driving beat for the road, sneaky bass for the station, bright and big at home."""
    B=60/140;y=np.zeros(int((T+2)*SR));hz=lambda m:440*2**((m-69)/12);sec=lambda n:K[n][0]/FPS
    def put(a,s,v):
        i=int(a*SR)
        if 0<=i<len(y): y[i:i+len(s)]+=v*s[:len(y)-i]
    def bass(m,d): x=tt(d);p=2*np.pi*hz(m)*x;return np.tanh(2.2*(np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p)))*np.minimum(1,x*200)*np.exp(-x*3.5)*np.minimum(1,(d-x)*60)
    def pluck(m,d=.4,b=1.): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*h*x)*np.exp(-x*(8+5*h))/h**b for h in range(1,6))
    def pad(m,d): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*c*x)+.3*np.sin(4*np.pi*hz(m)*c*x) for c in(.997,1,1.004))/3*np.minimum(1,x*4)*np.minimum(1,(d-x)*4)
    x=tt(.35);kick=np.sin(2*np.pi*(48*x+2.6*(1-np.exp(-x*30))))*np.exp(-x*10);x=tt(.22);clap=nm(bp(nz(.22),900,5000))*np.exp(-x*20);x=tt(.05);hat=nm(bp(nz(.05),6000,15000))*np.exp(-x*80)
    stop0,stop1=sec("blue"),sec("cell");q0,q1=sec("answer")+(K["answer"][1]-K["answer"][0])/FPS*.35,sec("fine");home=sec("legend");n=int(T/(B/2))+1
    for i in range(n):
        a=i*B/2;bar=(i//8)%4;road=a<stop0;st=stop1<=a<home;hm=a>=home
        if stop0<=a<stop1 or q0<=a<q1: continue                     # the music stops: blue lights, and the big lie
        if road:
            r=[33,33,29,31][bar];put(a,bass(r+(12 if i%4==3 else 0),B*.45),.55);put(a,pluck([69,72,76,72,69,76,72,79][i%8]-[0,0,4,2][bar],.25,.8),.16)
            if a>sec("grin"):
                if i%2==0: put(a,kick,.95)
                if i%4==2: put(a,clap,.4)
                put(a+B/4,hat,.18);put(a,hat,.1)
            if i%8==0: put(a,pad([57,57,53,55][bar],B*4),.12);put(a,pad([64,64,60,62][bar],B*4),.1)
        elif st:
            r=[40,40,45,43][bar]
            if i%8 in(0,3,4,6): put(a,bass(r+[0,0,0,3,7,0,6,0][i%8],B*.35),.5)
            if i%4==2: put(a,pluck(r+36,.18),.28);put(a,pluck(r+39,.18),.22)
            if i%2: put(a,hat,.16)
            if i%8==4: put(a,clap,.22)
        elif hm:
            r=[36,43,45,41][bar];ch=[[60,64,67],[59,62,67],[60,64,69],[60,65,69]][bar];put(a,bass(r,B*.45),.5);put(a,pluck(ch[i%3]+12,.35,.7),.3)
            if i%2==0: put(a,kick,.95)
            if i%4==2: put(a,clap,.42)
            put(a+B/4,hat,.2)
            if i%8==0:
                for m in ch: put(a,pad(m,B*4),.12)
    return nm(y[:int(T*SR)])
def sound(L,K,W,ln,total):
    T=total/FPS;N=int(T*SR);v=np.zeros(N);s=np.zeros(N+4*SR);sec=lambda n:K[n][0]/FPS;dur=lambda n:(K[n][1]-K[n][0])/FPS
    for n,(a,_) in ln.items(): y=librosa.load(OUT/L/f"{n}.wav",sr=SR)[0];i=int(a*SR);v[i:i+len(y)]+=y[:N-i]
    def put(t,y,g): i=max(0,int(t*SR));s[i:i+len(y)]+=g*y[:len(s)-i]
    road=dur("hook")+dur("blast")+dur("grin");put(0,engine(road,5.2,7.4)*np.minimum(1,(road-tt(road))*8),.34);put(sec("blast")+1.35,fx("whoosh",.9),.6);put(sec("blast")-.05,fx("whoosh",.45),.45);put(0,fx("boom",.8),.6);put(sec("grin")+1.2,fx("pop",.14),.35)
    end=sec("cell");rain=nm(bp(nz(end),900,9000))*(1+.2*np.sin(tt(end)*1.7));put(0,rain*np.minimum(1,(end-tt(end))*8),.10)
    put(sec("arrive"),fx("whoosh",.6),.4);put(sec("car")+.7,fx("clang",.5),.3);put(sec("car")+.72,fx("chime",1.2),.35);put(sec("car")+1.4,engine(.9,1.2,4.5,.5)*np.exp(-tt(.9)*1.5),.28)
    b=sec("burnout");put(b,engine(1.25,1.3,1.6),.22);d=dur("burnout")-1.25;put(b+1.25,engine(d,3.5,7.6,.4),.42);put(b+1.3,fx("screech",d-.05),.4);put(b+1.22,fx("boom",.7),.7)
    f=sec("floor");d=dur("floor")+dur("flat");put(f,engine(d,3.0,8.4,.7),.36);put(f+.35,fx("boom",.8),.75);put(f+.3,fx("riser",d-.3),.22);put(sec("flat"),fx("whoosh",.7),.6)
    b=sec("blue");d=dur("blue");put(b,engine(.42,8,6),.25);put(b+.42,fx("siren",d-.42)*np.minimum(1,.35+tt(d-.42)*.8),.32);put(b+.4,fx("scratch",.35),.55);put(b+1.05,fx("pop",.14),.5)
    put(sec("cell"),fx("clang",1.3),.75);put(sec("cell")+2.65,fx("boom",.6),.45);put(sec("ask")+.02,fx("pop",.14),.35);put(sec("ask")+1.4,fx("stamp",.3),.5);put(sec("answer")+.78,fx("pop",.14),.4);put(sec("stare"),fx("cricket",dur("stare")),.10)
    put(sec("fine")+.07,fx("whoosh",.25),.4);put(sec("fine")+.32,fx("stamp",.35),.8);put(sec("mad")+.52,fx("boom",.6),.55);put(sec("ban")+.55,fx("whoosh",.22),.35);put(sec("ban")+.75,fx("stamp",.4),1.)
    for q in(1.6,1.78,1.9,2.15,2.3):
        if q<dur("sneak"): put(sec("sneak")+q,fx("click",.2),.5)
    put(sec("sneak"),fx("whoosh",.35),.3);put(sec("legend"),fx("crowd",dur("legend")+.4),.32);put(sec("legend"),fx("chime",1.2),.3);put(sec("prince"),fx("coins",1.0),.42);put(sec("prince")+.55,fx("pop",.14),.4)
    g=sec("faster");put(g+.75,fx("whoosh",.3),.3);put(g+1.2,fx("pop",.14),.35);d=max(.3,dur("faster")-1.75);put(g+1.75,engine(d,1.5,8.2,.6),.5);put(g+1.75,fx("boom",.8),.8);put(g+1.75,fx("riser",d),.3)
    def rms(x): b=x[:len(x)//2400*2400].reshape(-1,2400);q=np.sqrt((b**2).mean(1));return np.sqrt((q[q>q.max()*.06]**2).mean())
    m=music(T,K);s=s[:N];R=rms(v);m*=.5*R/rms(m);s*=.5*R/rms(s);cap=.7*np.abs(v).max();s=cap*np.tanh(s/cap)   # music and effects sit at half the voice, no ducking
    print(L,"music %.1f dB, effects %.1f dB against the voice"%(20*np.log10(rms(m)/R),20*np.log10(rms(s)/R)));mix=v+s+m
    sf.write(OUT/L/"raw.wav",mix/max(1,np.abs(mix).max()/.95),SR)
def make(L):
    K,W,ln,total=plan(L);D=OUT/L;ev,ts=captions(W,total/FPS,L);fl=[a for a,x,n in W if n=="floor"];o=SPEED[L];wt=[a for a,x,n in W if n=="floor"];num=[a for a,x in ((a,x.lower()) for a,x,n in W if n=="floor") if re.match(r"hundred|fifty|ninety|sesenta|cuarenta|diez",x)]
    a0=K["floor"][0]/FPS+.35;a1=K["flat"][1]/FPS;kx=[a0,*num,a1];ky=[q[1] for q in o];print(L,"dial",[round(x,2) for x in kx],ky);assert len(kx)==len(ky)
    for f in range(int(a0*FPS),K["flat"][1]):
        t=f/FPS;v=int(np.interp(t,kx,ky));j=int(6*np.sin(f*2.3));ev.append(f"Dialogue: 0,{ts(t)},{ts(t+1/FPS)},Num,,0,0,0,,{{\\pos({540+j},330)}}{v}");ev.append(f"Dialogue: 0,{ts(t)},{ts(t+1/FPS)},Unit,,0,0,0,,{{\\pos({540+j},480)}}{'MPH' if L=='en' else 'KM/H'}")
    ev=[e.replace(",,{\\fscx90",",,{\\pos(540,1345)\\fscx90") for e in ev];(D/"subs.ass").write_text(HEAD+"\n".join(ev)+"\n")
    sound(L,K,W,ln,total);subprocess.run(["ffmpeg","-y","-v","error","-i",D/"raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=9,volume=2.2dB,alimiter=limit=0.84:level=false","-ar",str(SR),D/"mix.wav"],check=True)
    shots=H/"out/smokey/shots";args=[];flt=[]
    for i,n in enumerate(ORDER):
        p=next(shots.glob(f"[0-9][0-9]_{n}.mp4"));args+=["-i",p];c=K[n][1]-K[n][0];flt.append(f"[{i}:v]trim=start_frame={OFF.get(n,0)}:end_frame={c+OFF.get(n,0)},setpts=PTS-STARTPTS{',hflip' if n in FLIP else ''}[v{i}]")
    fonts=H.parent.parent/"assets";flt.append("".join(f"[v{i}]" for i in range(len(ORDER)))+f"concat=n={len(ORDER)}:v=1[c];[c]subtitles={D/'subs.ass'}:fontsdir={fonts},format=yuv420p[o]")
    out=OUT/f"smokey_{L}.mp4";subprocess.run(["ffmpeg","-y","-v","error",*map(str,args),"-i",str(D/"mix.wav"),"-filter_complex",";".join(flt),"-map","[o]","-map",f"{len(ORDER)}:a","-c:v","libx264","-crf","17","-preset","fast","-r",str(FPS),"-c:a","aac","-b:a","256k","-shortest","-movflags","+faststart",str(out)],check=True);print(out,total/FPS)
if __name__!="__main__": pass
elif sys.argv[1]=="plan":
    P=[plan(L)[0] for L in sys.argv[2:] or ("en","es")];(H/"smokey_timing.txt").write_text("".join(f"{n:8} {max(p[n][1]-p[n][0] for p in P)/FPS+.034:.3f} 1\n" for n in ORDER));[print(n,*[round((p[n][1]-p[n][0])/FPS,2) for p in P]) for n in ORDER]
else: make(sys.argv[1])
