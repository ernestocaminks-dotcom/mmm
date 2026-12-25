"""Mix voice, music and effects; write timing.json. usage: python audio.py story.json outdir"""
import sys,json,re,difflib,subprocess,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
story=json.load(open(sys.argv[1])); O=sys.argv[2]; SR=44100; rng=np.random.default_rng(7)
def load(p): return librosa.load(p,sr=SR,mono=True)[0]
norm=lambda w: re.sub(r"[^a-z0-9]","",w.lower())
wm=WhisperModel("base.en",compute_type="int8")
voice=[];words=[];t=0.05;voice.append(np.zeros(int(t*SR)))
for i,l in enumerate(story["speech"]):
    a=load(f"{O}/v{i}.wav"); a,_=librosa.effects.trim(a,top_db=38); a=a/np.abs(a).max()*.85
    seg=[w for s in wm.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),word_timestamps=True)[0] for w in s.words]
    ref=l["text"].split(); st=[None]*len(ref)
    for b in difflib.SequenceMatcher(None,[norm(x) for x in ref],[norm(w.word) for w in seg]).get_matching_blocks():
        for k in range(b.size): st[b.a+k]=seg[b.b+k].start
    st[0]=0; known=[k for k,v in enumerate(st) if v is not None]
    st=np.maximum.accumulate(np.interp(range(len(ref)),known+[len(ref)],[st[k] for k in known]+[len(a)/SR]))
    print(f"line {i}: {len(a)/SR:.2f}s matched {len(known)}/{len(ref)}")
    words+=[{"t":round(t+float(s),3),"w":w} for s,w in zip(st,ref)]
    voice+=[a,np.zeros(int(l["gap"]*SR))]; t+=len(a)/SR+l["gap"]
voice=np.concatenate(voice); N=len(voice); T=N/SR
shots=[];k=0
for s in story["shots"]: shots.append({"start":0 if k==0 else max(0,words[k]["t"]-.04)}); k+=len(s["line"].split())
assert k==len(words),(k,len(words))
for a,b in zip(shots,shots[1:]+[{"start":T}]): a["end"]=b["start"]
tt=lambda d: np.arange(int(d*SR))/SR
def bp(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);return np.fft.irfft(F,len(x))
nz=lambda d: rng.standard_normal(int(d*SR)); nm=lambda x: x/np.abs(x).max()
def fx(n):
    if n=="saw": x=tt(.55); return .5*nm(bp(nz(.55)[:len(x)],1500,6000)*np.abs(np.sin(2*np.pi*4.5*x))**.6)
    if n=="crack": x=tt(.35); return .9*nm(bp(nz(.35),900,9000)*(np.exp(-x*40)+.6*np.exp(-np.abs(x-.07)*90)+.4*np.exp(-np.abs(x-.13)*90)))
    if n=="splash": x=tt(.7); return .5*nm(bp(nz(.7),500,5000)*np.minimum(x*30,1)*np.exp(-x*6))
    if n=="whoosh": x=tt(.4); return .5*nm(bp(nz(.4),300,3500)*np.sin(np.pi*x/.4)**2)
    if n=="bell": x=tt(1.3); return .35*nm(sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,a,d in [(880,1,3),(1318,.6,4),(2210,.4,6),(2960,.25,8)]))
    if n=="gull":
        x=tt(.8); f=1500+500*np.sin(np.pi*((x*2.6)%1)); return .16*nm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*((x*2.6)%1))**.7)
    if n=="wind": x=tt(2.6); return .3*nm(bp(nz(2.6),200,1100)*np.sin(np.pi*x/2.6))
    if n=="chime": x=tt(1.4); return .3*nm(sum(np.where(x>i*.06,np.sin(2*np.pi*f*x)*np.exp(-np.maximum(x-i*.06,0)*5),0) for i,f in enumerate([784,988,1175,1568,1976])))
    if n=="coins": x=tt(.9); return .3*nm(sum(np.where(x>d,np.sin(2*np.pi*f*x)*np.exp(-np.maximum(x-d,0)*22),0) for d,f in zip([0,.08,.19,.27,.4,.52],[3100,3700,2900,4100,3400,3900])))
    if n=="slam": x=tt(.45); return .95*nm(np.sin(2*np.pi*(70+60*np.exp(-x*30))*x)*np.exp(-x*12)+.5*nm(bp(nz(.45),200,2500))*np.exp(-x*28))
    if n=="laugh":
        L=int(1.7*SR);y=np.zeros(L)
        for i in range(4):
            h=load(f"{O}/ha{i}.wav");h,_=librosa.effects.trim(h,top_db=35);h=h[:L-int(i*.07*SR)];y[int(i*.07*SR):int(i*.07*SR)+len(h)]+=nm(h)
        return .5*nm(y)*np.minimum(1,(L-np.arange(L))/(.15*SR))
    raise KeyError(n)
sfx=np.zeros(N+3*SR)
for s,z in zip(story["shots"],shots):
    for e in s.get("sfx",[]):
        y=fx(e["s"]); a=int((z["start"]+e["at"]*(z["end"]-z["start"]))*SR); sfx[a:a+len(y)]+=y[:len(sfx)-a]
sfx=sfx[:N]
def pluck(f,d=.5):
    x=tt(d);return sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(7+4*h))/h for h in (1,2,3,4))
mus=np.zeros(N+2*SR);beat=60/132/2;ch=[[57,60,64],[53,57,60],[55,59,62],[52,56,59]]
for i in range(int(T/beat)):
    c=ch[(i//8)%4];f=lambda m:440*2**((m-69)/12);a=int(i*beat*SR)
    for m,v in [(c[[0,1,2,1,0,2,1,2][i%8]]+12,.5)]+([(c[0]-12,.9)] if i%4==0 else []):
        y=v*pluck(f(m));mus[a:a+len(y)]+=y
mus=nm(mus[:N])
env=np.convolve(np.abs(voice),np.ones(2205)/2205,"same");duck=1-.45*np.clip(env/.1,0,1)
mix=voice+sfx*.55+mus*.13*duck
sf.write(f"{O}/mix_raw.wav",mix/max(1,np.abs(mix).max()/.95),SR)
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{O}/mix_raw.wav","-af","loudnorm=I=-14:TP=-1.2:LRA=9","-ar","48000",f"{O}/mix.wav"],check=True)
fps=story["fps"];nf=int(round(T*fps));e=[float(env[min(N-1,int((i+.5)/fps*SR))]) for i in range(nf)];m=max(e)
json.dump({"total":T,"frames":nf,"shots":shots,"words":words,"env":[round(x/m,3) for x in e]},open(f"{O}/timing.json","w"))
print(f"total {T:.2f}s, {nf} frames; shots",[round(s['end']-s['start'],2) for s in shots])
