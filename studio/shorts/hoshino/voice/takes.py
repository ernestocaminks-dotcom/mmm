"""Clearer takes. No word differs; only the sounds and the breaths are written by hand. python3 takes.py try [lines] | pick name=index ..."""
import sys,json,pathlib
H=pathlib.Path(__file__).resolve().parent;O=str(H.parent/"out/voice");cmd,pick=sys.argv[1],sys.argv[2:];code=(H/"voice.py").read_text().split("for name,text,gap,*_ in D")[0];sys.argv=["x",str(H/"s.json"),"en",O];exec(code)
T={l[0]:l[1] for l in D["lines"]};B={k:phon(v) for k,v in T.items()};S0=1.18
def one(ph,sp):
    ids=[vocab[c] for c in ph if c in vocab];a=net.run(None,{"input_ids":np.array([[0,*ids,0]],dtype=np.int64),"style":style[len(ids)],"speed":np.array([sp],dtype=np.float32)})[0].squeeze();return librosa.effects.trim(a,top_db=44)[0]
def say(parts):
    """parts: [(phonemes, speed) or seconds of air]"""
    L=[];[L.append(np.zeros(int(p*24000)) if isinstance(p,float) else (lambda a:a/np.abs(a).max()*.85)(one(*p))) for p in parts];return np.concatenate(L).astype(np.float32)
def hear(a,sz=None): return list(w for s in (sz or wm).transcribe(np.concatenate([np.zeros(6000),librosa.resample(a,orig_sr=24000,target_sr=16000),np.zeros(6000)]).astype("float32"),language="en",word_timestamps=True)[0] for w in s.words)
def rep(k,*ab):
    p=B[k]
    for a,b in ab: assert a in p,(k,a,p);p=p.replace(a,b)
    return p
def V():
    exec((H/"variants.py").read_text(),globals());return VAR
if cmd=="ph": [print(k,v) for k,v in B.items()];sys.exit()
VAR=V()
if cmd=="try":
    for k,q in VAR.items():
        if pick and k not in pick: continue
        for i,v in enumerate(q): v=v if isinstance(v,list) else [v];a=say(v);print(k,i,round(len(a)/24000,2),"|","".join(w.word for w in hear(a)),flush=True)
    sys.exit()
R=json.load(open(f"{O}/words.json"));nn=lambda w:re.sub(r"[^\w]","",w.lower())
for l in D["lines"]: next(r for r in R if r["shot"]==l[0])["gap"]=l[2]
for p in pick:
    k,i=p.split("=");v=VAR[k][int(i)];a=say(v if isinstance(v,list) else [v]);sf.write(f"{O}/{k}.wav",a,24000);r=next(r for r in R if r["shot"]==k);ws=hear(a);ref=T[k].split();st=[None]*len(ref)
    for b in difflib.SequenceMatcher(None,[nn(x) for x in ref],[nn(w.word) for w in ws]).get_matching_blocks():
        for j in range(b.size): st[b.a+j]=max(0.,float(ws[b.b+j].start)-.375)
    st[0]=0.;kn=[j for j,v in enumerate(st) if v is not None];st=np.maximum.accumulate(np.interp(range(len(ref)),kn+[len(ref)],[st[j] for j in kn]+[len(a)/24000]));r["len"]=len(a)/24000;r["words"]=[[round(float(t),3),x] for t,x in zip(st,ref)];print(k,round(r["len"],2),r["words"])
for f in(f"{O}/words.json",H/"words.json"): json.dump(R,open(f,"w"),ensure_ascii=False)
print("total",round(.03+sum(r["len"]+r["gap"] for r in R),2))
