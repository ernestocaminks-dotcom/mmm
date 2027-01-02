"""Third pass: the weak first sounds of "It's", "A month" and "Reworked" said more clearly. No word differs; the line starts stay where they are (the pause after the line gives or takes).
usage: python takes2.py ../out/voice try|name=index ..."""
import sys,json,pathlib
H=pathlib.Path(__file__).resolve().parent;O=sys.argv[1];pick=sys.argv[2:];code=(H/"voice.py").read_text().split("for name,text,gap,*_ in D")[0];sys.argv=["x",str(H/"s.json"),"en",O];exec(code)
D["say"].pop("Jimny",None);T={l[0]:l[1] for l in D["lines"]};b,m,j=phon(T["badly"]),phon(T["month"]),phon(T["jimny"]);print(b,"|",m,"|",j)
V={"badly":[("ˈɪts sˈɛlɪŋ bˈædli.",1.18),("ˈɪts sˈɛlɪŋ bˈædli.",1.08),("ˈɪˌts sˈɛlɪŋ bˈædli.",1.0),("ˈɪts — sˈɛlɪŋ bˈædli.",1.18)],
"month":[("ˈA mˈʌnθ.",1.18),("ˈə mˈʌnθ.",1.0),("ˈʌ mˈʌnθ.",1.05),("ˈA mˈʌnθ.",1.3)],
"jimny":[("ɹˌiwˈɜɹkt,"+j.split(",",1)[1],1.18),("ɹˈiwˈɜɹkt,"+j.split(",",1)[1],1.18),("ɹˈi wˈɜɹkt,"+j.split(",",1)[1],1.22)]}
def say(ph,sp):
    ids=[vocab[c] for c in ph if c in vocab];a=net.run(None,{"input_ids":np.array([[0,*ids,0]],dtype=np.int64),"style":style[len(ids)],"speed":np.array([sp],dtype=np.float32)})[0].squeeze();a,_=librosa.effects.trim(a,top_db=40);return a/np.abs(a).max()*.85
def hear(a): return list(w for s in wm.transcribe(np.concatenate([np.zeros(4000),librosa.resample(a,orig_sr=24000,target_sr=16000),np.zeros(4000)]).astype("float32"),language="en",word_timestamps=True)[0] for w in s.words)
if pick==["try"]:
    for k,q in V.items():
        for i,(ph,sp) in enumerate(q): a=say(ph,sp);print(k,i,round(len(a)/24000,3),"".join(w.word for w in hear(a)))
    sys.exit()
R=json.load(open(H/"words.json"))
for p in pick:
    k,i=p.split("=");a=say(*V[k][int(i)]);sf.write(f"{O}/{k}.wav",a,24000);r=next(r for r in R if r["shot"]==k);L=len(a)/24000;ws=hear(a);old=r["words"];sc=L/r["len"]
    r["gap"]=round(r["gap"]-(L-r["len"]),6);assert r["gap"]>=.01,(k,r["gap"]);r["len"]=L;ref=T[k].split()
    r["words"]=[[round(max(0,float(w.start)-.25),3) if n0 else 0.,x] for n0,(x,w) in enumerate(zip(ref,ws))] if len(ws)==len(ref) else [[round(t*sc,3),x] for t,x in old];print(k,r)
json.dump(R,open(f"{O}/words.json","w"),ensure_ascii=False);json.dump(R,open(H/"words.json","w"),ensure_ascii=False);print("total",.03+sum(r["len"]+r["gap"] for r in R))
