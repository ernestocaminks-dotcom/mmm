"""Better takes for four lines, after voice.py. Not one word differs: only the sounds are written out by hand, because speech recognition misheard the first takes
("Sadaio Shio-no", "And he says", "Jimney"). usage: python takes.py ../out/voice   (needs s.json from mk.py; writes the wavs and updates words.json)"""
import sys,json,pathlib
H=pathlib.Path(__file__).resolve().parent;O=sys.argv[1];code=(H/"voice.py").read_text().split("for name,text,gap,*_ in D")[0];sys.argv=["x",str(H/"s.json"),"en",O];exec(code)
D["say"].pop("Jimny",None);T={l[0]:l[1] for l in D["lines"]};after=lambda s,k:phon("X"+s.split(k,1)[1])[len(phon("X")):] if k else phon(s)
P={"hope":"sˌɑdɑjˈoʃi, ˈOnOz kˈʌmpəni,"+phon("X, Hope, built this little four-wheel drive.").split(",",1)[1],
   "film":"ðˈɛn —"+phon("X, he says, he saw it on film, creeping up like a cicada on a tree.").split(",",1)[1],"jimny":phon(T["jimny"]),"paid":phon(T["paid"])}
R=json.load(open(f"{O}/words.json"))
for r in R:
    name=r["shot"]
    if name not in P: continue
    ids=[vocab[c] for c in P[name] if c in vocab];a=net.run(None,{"input_ids":np.array([[0,*ids,0]],dtype=np.int64),"style":style[len(ids)],"speed":np.array([D["speed"]],dtype=np.float32)})[0].squeeze()
    a,_=librosa.effects.trim(a,top_db=40);a=a/np.abs(a).max()*.85;sf.write(f"{O}/{name}.wav",a,24000)
    seg=[w for s in wm.transcribe(librosa.resample(a,orig_sr=24000,target_sr=16000),language="en",word_timestamps=True)[0] for w in s.words];ref=T[name].split();st=[None]*len(ref)
    for b in difflib.SequenceMatcher(None,[n(x) for x in ref],[n(w.word) for w in seg]).get_matching_blocks():
        for k in range(b.size): st[b.a+k]=float(seg[b.b+k].start)
    st[0]=0.;kn=[k for k,v in enumerate(st) if v is not None];st=np.maximum.accumulate(np.interp(range(len(ref)),kn+[len(ref)],[st[k] for k in kn]+[len(a)/24000]));r["len"]=len(a)/24000;r["words"]=[[round(float(t),3),w] for t,w in zip(st,ref)];print(name,round(r["len"],2),"".join(w.word for w in seg),r["words"])
json.dump(R,open(f"{O}/words.json","w"),ensure_ascii=False);json.dump(R,open(H/"words.json","w"),ensure_ascii=False);print("total",.03+sum(r["len"]+r["gap"] for r in R))
