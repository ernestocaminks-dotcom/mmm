"""Cuts "The Apology at 222 mph": python make.py [sound|cards|half|warp]   (needs out/voice/*.wav and the rendered shots)
Tools come from part 2 (../nagata2/make.py): captions, stamps, cards, the engine built from grains of a real recording. New here: heat haze on one shot, a V12 and a V6 made from the same recording."""
import sys,json,subprocess,pathlib,importlib.util,numpy as np,soundfile as sf,librosa
H=pathlib.Path(__file__).resolve().parent;_s=importlib.util.spec_from_file_location("part2",H.parent/"nagata2/make.py");p2=importlib.util.module_from_spec(_s);_s.loader.exec_module(p2)
OUT=H/"out";SR,FPS=p2.SR,p2.FPS;fx,fade,bp,nm,nz,tt,amb=p2.fx,p2.fade,p2.bp,p2.nm,p2.nz,p2.tt,p2.amb
SH=[(l.split()[0],round(float(l.split()[1])*FPS)) for l in open(H/"nagata3_timing.txt") if l.strip() and l[0]!="#"];K={};f=0
for n,c in SH: K[n]=(f,f+c);f+=c
TOTAL=f;T=TOTAL/FPS;at=lambda n,d=0.:K[n][0]/FPS+d;dur=lambda n:(K[n][1]-K[n][0])/FPS
LEAD=.03;W=[];LN=[];t=LEAD
for l in json.load(open(H/"voice/words.json")): LN.append((l["shot"],t,l["len"]));W+=[(t+a,x,t+l["len"]) for a,x in l["words"]];t+=l["len"]+l["gap"]
KEEP={"Supra","Option","Smokey","Nagata","British","Italy","Toyota","Century","Celsius","Top","Gear","V12","GT-R"}
SP=[("222 miles","222 miles",0),("V12 Supra.","V12 Supra",0),("Then,","then",0),("sorry,","SORRY",1),("Smokey Nagata,","SMOKEY NAGATA",1),("the Century.","the Century",0),("two turbos.","TWO TURBOS",1),("217 miles","217 miles",0),("107 Celsius.","107 CELSIUS",1),("five runs,","five runs",0),("236,","236",1),("second radiator.","second radiator",0),("a GT-R.","a GT-R",0),("own GT-R.","own GT-R",0),("he sorry for?","he sorry for?",0),("revenge match.","REVENGE MATCH",1),("234.","234",1),("249.","249",1),("249 miles","249 miles",0),("So, will he?","SO, WILL HE?",1)]
for k,v in dict(OUT=OUT,SH=SH,K=K,TOTAL=TOTAL,T=T,W=W,LN=LN,KEEP=KEEP,SP=SP).items(): setattr(p2,k,v)
p2.at=at;p2.dur=dur;p2.col=lambda s:p2.ORG if s.startswith('HIS WORDS') else p2.RED if s=='DISPUTED' else p2.GRN
# ---------------------------------------------------------------- stamps and cards. Every word here is from the locked script
WH,AM,SF,RED=p2.WH,p2.AM,p2.SF,p2.RED;REP="REPORTED, OPTION";CONV=("OUR CONVERSION",34,SF)
w=lambda s:next(a for a,x,_ in W if x.startswith(s))
# text, from, to, y, x, scale
STAMPS=[(REP,0,at("who"),60,20,.86),("REENACTMENT",0,at("who"),60,585,.86),(REP,at("radrear"),at("streak"),60,40,1),(REP,at("streak"),at("needle"),60,40,1),
("HIS WORDS",24.99,26.78,60,20,.80),(REP,at("needle",.1),26.78,60,510,.80),("REENACTMENT",at("eyes"),at("pass"),368,20,.70),(REP,at("bars"),at("ask"),60,40,1),("DISPUTED",at("board"),at("bay"),60,40,1),(REP,at("bay"),at("gtr"),60,40,1),
(REP,at("gtr"),at("climb"),60,40,1),("HIS WORDS, TOP GEAR, 2020",at("older"),at("folder"),40,40,1)]
OPEN=[("222 MPH",132,AM),("SORRY",84,WH),("358.22 KM/H = 222.6 MPH",42,WH),CONV,("NARDÒ, ITALY, 2008",42,SF)]
GAP=[("GT-R: 377.246 KM/H = 234.4 MPH",46,AM),("SUPRA: 222.6",46,WH),("2008 TARGET, PER OPTION: 236",46,RED),CONV]
# name, from, to, y, rows, x (None = centred)
CARDS=[("open",0,at("who"),190,OPEN,None),("name",7.75,at("arrest"),190,[("SMOKEY NAGATA",92,WH)],None),("eng",at("arrest"),at("track"),190,[("ENGLAND, 1998",96,WH)],None),
("ring",at("track"),at("lift"),190,[("A DIFFERENT SUPRA",76,AM),("TEST TRACK",50,WH),("ONE LAP: ABOUT 12.6 KM",50,WH)],None),
("v12a",at("lift",.1),15.62,150,[("TOYOTA CENTURY V12",72,WH)],None),("v12b",15.62,at("radrear"),150,[("TOYOTA CENTURY V12",72,WH),("+ 2 TURBOS",96,AM)],None),
("rad1",at("radrear",.1),at("radfront"),190,[("RADIATOR 1",100,WH)],None),("rad2",at("radfront"),at("streak"),190,[("RADIATOR 2",100,AM)],None),
("hot",at("streak"),at("needle"),190,[("OVERHEATS",112,RED),("ABOVE 350 KM/H",84,WH),("350 KM/H = 217.5 MPH",46,SF),CONV],None),
("w107",24.99,26.78,180,[("WATER:",44,WH),("107°C",104,RED)],44),("w85",at("needle",.1),26.78,180,[("PLAN:",40,SF),("ABOUT 85°C",60,WH)],560),
("runs",at("bars"),at("ask"),190,[("5 RUNS LISTED,",80,WH),("ALL OVER 350 KM/H",66,AM)],None),("target",at("board"),at("bay"),190,[("TARGET, PER OPTION:",48,SF),("380 KM/H = 236 MPH",78,RED),CONV,("OTHER REPORTS: 400 KM/H",54,WH)],None),
("heat",35.5,at("gtr"),190,[("NOT JUST HEAT?",94,WH)],None),("n2013",at("gtr"),42.17,190,[("NARDÒ, 2013",104,WH)],None),("rev",42.17,at("climb"),190,[("NARDÒ, 2013",56,SF),("REVENGE MATCH",92,AM)],None),
("g1",43.53,45.07,110,GAP[:1]+GAP[3:],None),("g3",45.07,at("older"),110,GAP,None),
("c249",49.2,at("folder"),170,[("400 KM/H = 249 MPH",72,WH),CONV],None),("none",at("folder",.35),at("last"),110,[("NO VERIFIED",96,WH),("RECORD FOUND",96,WH)],None),("last",at("last"),T,330,[("249?",220,AM)],None)]
# ---------------------------------------------------------------- heat haze over the hot car: rows and columns of the finished shot sway by a few pixels
def warp():
    from scipy.ndimage import map_coordinates
    src=shot("shimmer");n=K["shimmer"][1]-K["shimmer"][0];rd=subprocess.Popen(["ffmpeg","-v","error","-i",src,"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE);wr=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-crf","12","-pix_fmt","yuv420p",OUT/"shimmer.mp4"],stdin=subprocess.PIPE)
    y,x=np.mgrid[0:1920,0:1080].astype(np.float32);band=np.exp(-((y-800)/360)**2)
    for i in range(n):
        q=np.frombuffer(rd.stdout.read(1080*1920*3),np.uint8).reshape(1920,1080,3);t=i/FPS;k=band*np.interp(t,[.15,.7],[0,1])*7
        dx=k*(np.sin(y/19+t*17+1.3*np.sin(x/71))+.6*np.sin(y/8.5+t*29+x/160))*.6;dy=k*.45*np.sin(y/31+x/47+t*13);wr.stdin.write(np.stack([map_coordinates(q[...,c],[y+dy,x+dx],order=1,mode="nearest") for c in range(3)],-1).tobytes())
    wr.stdin.close();wr.wait();rd.wait();print("haze done")
shot=lambda k:next((OUT/"nagata3/shots").glob(f"[0-9][0-9]_{k}.mp4"))
# ---------------------------------------------------------------- engines, all from the one real recording
lay=lambda *y:nm(sum(g*a[:min(len(b) for b,_ in y)] for a,g in y))
v12=lambda p,d,s=1:lay((p2.drive(p,d,s),1),(p2.drive([(a,h*1.5) for a,h in p],d,s+40),.55),(p2.drive([(a,h*1.004) for a,h in p],d,s+80),.6))   # twice the firing strokes of a six: a second voice a fifth up, smoother and higher
def v6(p,d,s=1):
    y=p2.drive([(a,h*.62) for a,h in p],d,s);x=tt(d)[:len(y)];hz=np.interp(x,*zip(*p))*13;ph=2*np.pi*np.cumsum(hz)/SR;return nm(bp(y,45,2400)+.05*np.abs(y).max()*np.sin(ph)*(1+.3*np.sin(2*np.pi*23*x)))   # deeper, darker, with the whistle of the turbos
def music():
    """A minor, 104 beats: pushing on the track, bare for the apology, dead on the question, wide for the return, open at the end."""
    B=60/104;y=np.zeros(int((T+3)*SR));hz=lambda m:440*2**((m-69)/12)
    def put(a,s,v):
        i=int(a*SR)
        if 0<=i<len(y): y[i:i+len(s)]+=v*s[:len(y)-i]
    def bass(m,d): x=tt(d);p=2*np.pi*hz(m)*x;return np.tanh(1.9*(np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p)))*np.minimum(1,x*150)*np.exp(-x*3)*np.minimum(1,(d-x)*50)
    def pluck(m,d=.5,b=1.1): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*h*x)*np.exp(-x*(6+5*h))/h**b for h in range(1,6))
    def pad(m,d): x=tt(d);return sum(np.sin(2*np.pi*hz(m)*c*x)+.25*np.sin(4*np.pi*hz(m)*c*x) for c in(.996,1,1.005))/3*np.minimum(1,x*2.5)*np.minimum(1,(d-x)*2.5)
    x=tt(.35);kick=np.sin(2*np.pi*(46*x+2.4*(1-np.exp(-x*30))))*np.exp(-x*10);x=tt(.2);snap=nm(bp(nz(.2),1100,5000))*np.exp(-x*24);x=tt(.05);hat=nm(bp(nz(.05),6500,15000))*np.exp(-x*85);x=tt(.12);tick=np.sin(2*np.pi*1900*x)*np.exp(-x*70)
    SEC=[(0,"tense"),(at("sorry"),"none"),(at("who"),"dark"),(at("track"),"work"),(at("radrear"),"tense"),(at("streak"),"work"),(at("needle"),"tense"),(at("pass"),"big"),(at("ask"),"none"),(at("bay"),"dark"),(at("gtr"),"big"),(43.5,"none"),(at("gap"),"dark"),(at("older"),"dark"),(at("slot"),"tense"),(at("folder"),"dark"),(at("last"),"tense"),(T+1,"none")]
    for i in range(int(T/(B/2))+1):
        a=i*B/2;s=[k for q,k in SEC if q<=a+.01][-1];bar=(i//8)%4;root=[33,29,36,31][bar];ch=[[57,60,64],[57,60,65],[55,60,64],[55,59,62]][bar]
        if s=="none": continue
        if i%8==0:
            for m in ch: put(a,pad(m,B*4.2),{"dark":.10,"work":.07,"tense":.11,"big":.15}[s])
        if s in("dark","tense"):
            if i%8==0: put(a,bass(root,B*1.6),.45)
            put(a,tick,.10 if i%2 else .16)
            if s=="tense" and i%2==0: put(a,kick,.6);put(a,bass(root,B*.45),.4)
        else:
            big=s=="big";put(a,bass(root+(12 if i%4==3 else 0),B*.43),.55);put(a,pluck(ch[i%3]+12,.45,.9) if big else pluck([69,64,69,72,71,69,64,62][i%8],.3),.24 if big else .16)
            if i%2==0: put(a,kick,.85)
            if i%4==2: put(a,snap,.36)
            put(a+B/4,hat,.15)
    e=np.ones(len(y))                                     # hard silences: pads and tails stop there as well
    for a,b in((at("sorry",.02),at("who")),(at("ask"),at("bay")),(43.53,at("gap"))): i,j=int(a*SR),int(b*SR);e[i:j]=0;k=int(.03*SR);e[i-k:i]=np.linspace(1,0,k)
    y*=e
    for a,d,g in((at("sorry",.1),dur("sorry")+dur("again"),.16),(33.15,1.9,.26),(at("last"),T-at("last")+.5,.28)):
        z=pad(33,d)+.5*pad(40,d);i=int(a*SR);y[i:i+len(z)]+=g*z[:max(0,len(y)-i)]
    return nm(y[:int(T*SR)])
def sound():
    N=int(T*SR);v=np.zeros(N);s=np.zeros(N+4*SR);e=np.zeros(N+4*SR)
    for n,a,_ in LN: y=librosa.load(OUT/"voice"/f"{n}.wav",sr=SR)[0];i=int(a*SR);v[i:i+len(y)]+=y[:N-i]
    def put(t,y,g,b=s): i=max(0,int(t*SR));b[i:i+len(y)]+=g*y[:max(0,len(b)-i)]
    P=lambda n,d,g,k,l=.4: put(at(n,d),fx(k,l),g);en=lambda n,y,g,a=.02,b=.03: put(at(n),fade(y,a,b),g,e)
    for n,k,g in [("sorry","farm",.05),("again","farm",.05),("who","night",.10),("arrest","night",.08),("track","farm",.05),("lift","shop",.08),("drop","shop",.08),("turbos","shop",.08),("radrear","shop",.08),("radfront","shop",.08),("board","farm",.04),("bay","farm",.06),("shut","farm",.06),("gap","farm",.05),("older","farm",.04),("slot","farm",.04),("folder","room",.09),("reach","farm",.04)]: put(at(n),fade(amb(k,dur(n)+.1)),g)
    wind=lambda d:nm(bp(nz(d),180,900)*(1+.5*np.sin(2*np.pi*.35*tt(d))));put(at("sorry"),fade(wind(dur("sorry")+dur("again")),.3,.2),.05);put(at("board"),fade(wind(dur("board")),.3,.2),.03)
    # 1: outside at full pull, inside, then the V12 winds down and the metal ticks
    en("dash",v12([(0,222),(dur("dash"),264)],dur("dash")+.03,11),1.0,.01);d=dur("wheel");en("wheel",bp(v12([(0,262),(d,276)],d,12),40,620),.50)
    d=1.7;y=bp(v12([(0,190),(.5,150),(d,96)],d,13),40,1800)*np.interp(tt(d),[0,.3,d],[.8,.5,0]);en("sorry",y,.55,.02,.3)
    for q in(1.0,1.35,1.62,2.0,2.55,2.95,3.3): put(at("sorry",q),nm(np.sin(2*np.pi*2650*tt(.12))*np.exp(-tt(.12)*60)+.5*np.sin(2*np.pi*4100*tt(.12))*np.exp(-tt(.12)*80)),.07)
    # 2: one chirp, then open air
    d=dur("arrest")+.7;put(at("who",.45),fade(p2.siren(d,600,1250,1.1)*np.interp(tt(d),[0,.6,1.6,d],[.3,1,.6,.1]),.05,.15),.17);P("arrest",.25,.20,"whoosh",.8);d=dur("track")+.03;y=v12([(0,205),(d,236)],d,14)*np.interp(tt(d),[0,.6,d],[1,.45,.16]);en("track",y,.80)
    # 3 and 4: hoist, clunk, two clicks, two radiators, ignition
    for i in range(15): put(at("lift",.10+i*.115),fx("ratchet",.10),.13)
    P("lift",1.2,.20,"whoosh",.7);P("drop",.40,.62,"clunk",.45);P("drop",.42,.45,"thud",.3);P("turbos",.28,.50,"clunk",.2);P("turbos",.28,.30,"click",.15);P("turbos",.62,.56,"clunk",.2);P("turbos",.62,.30,"click",.15)
    P("radrear",.14,.26,"clang",.5);P("radrear",.55,.24,"whoosh",.8);P("radrear",1.52,.55,"clunk",.3);P("radrear",1.52,.22,"click",.15);P("radfront",.30,.20,"whoosh",.7);P("radfront",.95,.55,"clunk",.25);P("radfront",.95,.25,"click",.15)
    d=dur("radfront")-1.18;en("radfront",np.concatenate([np.zeros(int(1.18*SR)),v12([(0,110),(.18,200),(d,170)],d,15)]),.62,.01,.08)
    # 5 and 6: hard pull, strain, warning tone, five passes with the third loudest
    d=dur("streak")+.03;en("streak",v12([(0,210),(d,280)],d,16),1.0);d=dur("shimmer")+.03;y=v12([(0,280),(.6,284),(d,274)],d,17);y*=1-.28*(np.sin(2*np.pi*11*tt(d))>.2)[:len(y)]*np.interp(tt(d),[.5,1],[0,1])[:len(y)];en("shimmer",y,.80);put(at("shimmer",.1),fade(nm(bp(nz(1.6),2500,9000)),.5,.3),.05)
    d=dur("needle");en("needle",bp(v12([(0,268),(d,272)],d,18),40,520),.34);d=dur("eyes");en("eyes",bp(v12([(0,270),(1.0,268),(d,282)],d,19),40,620),.36)
    for q in(24.99,25.45,25.91): x=tt(.30);put(q,fade(nm(np.sin(2*np.pi*392*x)+.4*np.sin(2*np.pi*784*x)),.01,.12),.13)
    dop=lambda d,h,s:v12([(0,h*1.10),(d*.45,h*1.08),(d*.60,h*.86),(d,h*.84)],d,s)*np.exp(-((tt(d)-d*.5)/(d*.26))**2);en("pass",dop(dur("pass"),262,20),.95)
    for i in range(5): d=.44;put(at("bars",.02+.27*i-.09),dop(d,250+[0,7,16,5,2][i],21+i),[.62,.66,1.0,.62,.58][i],e);put(at("bars",.18+.27*i),fx("card",.14),.24)
    # 7: nothing at all under the question, one hit on the number
    put(33.15,fx("boom",.9),.75);put(33.15,fx("low",1.5),.55)
    P("bay",.10,.30,"click",.15);P("bay",.30,.22,"cloth",.5);P("shut",.15,.18,"whoosh",.45);P("shut",.62,.62,"clunk",.3);P("shut",.62,.40,"thud",.2)
    # 9 and 10: a different engine; it climbs and is cut dead under the line
    a=at("gtr");d=43.53-a;put(a,fade(v6([(0,196),(1.9,262),(2.06,214),(4.4,282),(4.6,250),(d,300)],d,31),.02,.008),.95,e);P("gtr",0,.28,"whoosh",.7);P("gtrlow",.2,.22,"whoosh",.9);put(43.53,fx("thud",.3),.45);P("gap",.05,.18,"low",1.2)
    # 11: a low note picks up and keeps rising
    a=at("older");d=T-a;y=bp(p2.drive([(0,112),(3,126),(7,170),(d-2,214),(d,262)],d,33),40,1900)*np.interp(tt(d),[0,.8,5,9.3,d],[0,.30,.34,.50,1.0]);put(a,fade(y,.05,.01),.85,e)
    P("slot",.1,.22,"low",1.2);P("folder",.02,.25,"card",.2);P("folder",.70,.40,"paper",.45);P("folder",1.06,.30,"card",.16);P("last",0,.24,"whoosh",.9);P("last",.05,.14,"riser",1.28)
    def rms(x): b=x[:len(x)//2400*2400].reshape(-1,2400);q=np.sqrt((b**2).mean(1));return np.sqrt((q[q>q.max()*.06]**2).mean())
    m=music();s=(s+.75*e)[:N];k=rms(s);R=rms(v);env=np.convolve(np.abs(v),np.ones(4800)/4800,"same");duck=1-.45*np.clip(env/(.6*R),0,1)
    m*=.24*R/rms(m);s*=.30*R/k;cap=.55*np.abs(v).max();s=cap*np.tanh(s/cap);m*=duck;s*=1-.35*(1-duck)/.45
    print("music %.1f dB, effects %.1f dB against the voice"%(20*np.log10(rms(m)/R),20*np.log10(rms(s)/R)));mix=v+s+m;mix[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR));sf.write(OUT/"raw.wav",mix/max(1,np.abs(mix).max()/.95),SR);sf.write(OUT/"effects_only.wav",s/np.abs(s).max()*.9,SR)
    subprocess.run(["ffmpeg","-y","-v","error","-i",OUT/"raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=9,volume=2.6dB,alimiter=limit=0.84:level=false","-ar",str(SR),OUT/"mix.wav"],check=True)
def layers():
    """every sign as (picture, x, y, from, to), in the order they lie on the film"""
    L=[]
    for s,a,b,y,x,z in STAMPS:
        p=p2.stamp(s)
        if z!=1:
            im=p2.Image.open(p);p=OUT/f"{p.stem}_{int(z*100)}.png";im.resize((int(im.width*z),int(im.height*z)),p2.Image.LANCZOS).save(p)
        L.append((p,x,y,a,b))
    for q,a,b,y,rows,x in CARDS: p,c=p2.card(q,rows);L.append((p,c if x is None else x,y,a,b))
    return L
cuts={c for k in K.values() for c in k}
def film(half):
    args=[];flt=[];n=len(SH)
    for i,(k,c) in enumerate(SH): args+=["-i",OUT/"shimmer.mp4" if k=="shimmer" else shot(k)];flt.append(f"[{i}:v]trim=end_frame={c},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v{i}]")
    args+=["-i",OUT/"mix.wav"];flt.append("".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1[c0]");lay=layers();hard=lambda x:abs(x*FPS-round(x*FPS))<.01 and round(x*FPS) in cuts;ends={round(l[3]*FPS) for l in lay}
    for j,(p,x,y,a,b) in enumerate(lay):
        # on a cut a sign is simply there or gone with the picture; elsewhere it fades. Hard in: its own picture starts two frames early
        L=b-a;hi=hard(a) or p.name in("card_v12b.png","card_g3.png","card_rev.png");ho=hard(b) or round(b*FPS) in ends;e=2/FPS if hi else 0
        fx_=("" if hi else ",fade=in:st=0:d=0.1:alpha=1")+("" if ho else f",fade=out:st={L+e-.15:.3f}:d=0.15:alpha=1")
        args+=["-loop","1","-framerate","30","-t",f"{L+e+.1:.3f}","-i",p];flt.append(f"[{n+1+j}:v]format=rgba{fx_},setpts=PTS+{a-e}/TB[s{j}]");flt.append(f"[c{j}][s{j}]overlay=x={x}:y={y}:eof_action=pass:enable='between(t,{a-.01},{b-(.02 if ho and b<T else 0)})'[c{j+1}]")
    flt.append(f"[c{len(lay)}]subtitles={OUT/'subs.ass'}:fontsdir={p2.P1/'assets'},format=yuv420p[o]");out=OUT/("preview.mp4" if half else "nagata_part3.mp4")
    subprocess.run(["ffmpeg","-y","-v","error",*map(str,args),"-filter_complex",";".join(flt),"-map","[o]","-map",f"{n}:a","-frames:v",str(TOTAL),"-c:v","libx264","-crf","17" if not half else "23","-preset","medium" if not half else "veryfast","-r",str(FPS),"-c:a","aac","-b:a","256k","-movflags","+faststart",str(out)],check=True);print(out,T)
def beside():
    """he stands at the left before the board: there the captions sit on the board, not on his face"""
    p=OUT/"subs.ass";sec=lambda s:sum(float(x)*k for x,k in zip(s.split(":"),(3600,60,1)))
    p.write_text("\n".join(l.replace("pos(540","pos(700") if l.startswith("Dialogue") and at("reach",-.2)<=sec(l.split(",")[1])<at("last",-.05) else l for l in p.read_text().split("\n")))
if __name__=="__main__":
    a=sys.argv[1:];p2.ass();beside()
    p2.srt(OUT/"nagata_part3.srt")
    if "cards" in a: print([(p.name,x,y,p2.Image.open(p).size,round(u,2),round(q,2)) for p,x,y,u,q in layers()]);sys.exit()
    if "warp" in a: warp();sys.exit()
    sound()
    if "sound" not in a: warp();film("half" in a)
