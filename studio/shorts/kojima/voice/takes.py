"""Second pass: clearer takes. No word differs; only the sounds are written by hand. python3 takes.py ../out/voice try [lines] | name=index ..."""
import sys,json,pathlib
H=pathlib.Path(__file__).resolve().parent;O=sys.argv[1];pick=sys.argv[2:];code=(H/"voice.py").read_text().split("for name,text,gap,*_ in D")[0];sys.argv=["x",str(H/"s.json"),"en",O];exec(code)
T={l[0]:l[1] for l in D["lines"]};B={k:phon(v) for k,v in T.items()}
exec((H/"variants.py").read_text())
def say(ph,sp):
    ids=[vocab[c] for c in ph if c in vocab];a=net.run(None,{"input_ids":np.array([[0,*ids,0]],dtype=np.int64),"style":style[len(ids)],"speed":np.array([sp],dtype=np.float32)})[0].squeeze();a,_=librosa.effects.trim(a,top_db=44);return a/np.abs(a).max()*.85
def hear(a): return list(w for s in wm.transcribe(np.concatenate([np.zeros(6000),librosa.resample(a,orig_sr=24000,target_sr=16000),np.zeros(6000)]).astype("float32"),language="en",word_timestamps=True)[0] for w in s.words)
def first(a): e=[float(np.sqrt((a[i:i+1200]**2).mean())) for i in range(0,7200,1200)];return " ".join(f"{20*np.log10(x+1e-5):.0f}" for x in e)
if pick and pick[0]=="try":
    for k,q in V.items():
        if pick[1:] and k not in pick[1:]: continue
        print(k,B[k])
        for i,(ph,sp) in enumerate(q): a=say(ph,sp);print("  ",i,sp,round(len(a)/24000,2),"|",first(a),"|","".join(w.word for w in hear(a)))
    sys.exit()
R=json.load(open(f"{O}/words.json"));nn=lambda w:re.sub(r"[^\w]","",w.lower())
for l in D["lines"]:
    next(r for r in R if r["shot"]==l[0])["gap"]=l[2]
for p in pick:
    k,i=p.split("=");a=say(*V[k][int(i)]);sf.write(f"{O}/{k}.wav",a,24000);r=next(r for r in R if r["shot"]==k);ws=hear(a);ref=T[k].split();st=[None]*len(ref)
    for b in difflib.SequenceMatcher(None,[nn(x) for x in ref],[nn(w.word) for w in ws]).get_matching_blocks():
        for j in range(b.size): st[b.a+j]=max(0.,float(ws[b.b+j].start)-.375)
    st[0]=0.;kn=[j for j,v in enumerate(st) if v is not None];st=np.maximum.accumulate(np.interp(range(len(ref)),kn+[len(ref)],[st[j] for j in kn]+[len(a)/24000]));r["len"]=len(a)/24000;r["words"]=[[round(float(t),3),x] for t,x in zip(st,ref)];print(k,round(r["len"],2),r["words"])
for f in(f"{O}/words.json",H/"words.json"): json.dump(R,open(f,"w"),ensure_ascii=False)
print("total",round(.03+sum(r["len"]+r["gap"] for r in R),2))
