"""Fourth pass: "The" in "The boss, Osamu Suzuki" was swallowed (it lay at a tenth of the level of "boss"). A second take of the same line, same voice, says it with a light stress (dh, secondary stress, speed 1.12);
only its first word is used, joined to the old line in the silence before the b of "boss". No word differs. The line starts 26 ms earlier and nothing else moves.
usage: python takes3.py ../out/voice    (after voice.py, takes.py and takes2.py)"""
import sys,json,pathlib
H=pathlib.Path(__file__).resolve().parent;O=sys.argv[1];code=(H/"voice.py").read_text().split("for name,text,gap,*_ in D")[0];sys.argv=["x",str(H/"s.json"),"en",O];exec(code)
b=phon({l[0]:l[1] for l in D["lines"]}["boss"]);r=b.split(" ",1)[1];ms=lambda x:int(x*24)
def say(ph,sp,db):
    ids=[vocab[c] for c in ph if c in vocab];a=net.run(None,{"input_ids":np.array([[0,*ids,0]],dtype=np.int64),"style":style[len(ids)],"speed":np.array([sp],dtype=np.float32)})[0].squeeze();a,_=librosa.effects.trim(a,top_db=db);return a/np.abs(a).max()*.85
old=say(b,1.18,40);h=say("ðˌə "+r,1.12,46)[ms(20):ms(141)]*1.5;t=old[ms(90):].copy();k=ms(5);w=np.linspace(0,1,k);h[-k:]=h[-k:]*(1-w)+t[:k]*w;h[:k]*=w;a=np.concatenate([h,t[k:]])
R=json.load(open(H/"words.json"));i=next(i for i,x in enumerate(R) if x["shot"]=="boss");d=len(a)/24000-R[i]["len"];assert 0<d<.05,("already done?",d)
R[i-1]["gap"]=round(R[i-1]["gap"]-d,6);R[i]["len"]=len(a)/24000;R[i]["words"]=[[t if n0==0 else round(t+d,3),x] for n0,(t,x) in enumerate(R[i]["words"])];sf.write(f"{O}/boss.wav",a,24000);print(R[i-1],R[i])
for f in(f"{O}/words.json",H/"words.json"): json.dump(R,open(f,"w"),ensure_ascii=False)
