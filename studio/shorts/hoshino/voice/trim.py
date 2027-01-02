"""Takes the near-silence off both ends of every line (never off a sound) and moves the word times with it. Run once after takes.py: python3 trim.py"""
import json,pathlib,numpy as np,soundfile as sf
H=pathlib.Path(__file__).resolve().parent;O=H.parent/"out/voice";(O/"full").mkdir(exist_ok=True);R=json.load(open(O/"words.json"));tot=.03
for l in R:
    f=O/"full"/f"{l['shot']}.wav";p=O/f"{l['shot']}.wav"
    y,_=sf.read(p,dtype="float32");sf.write(f,y,24000)
    e=np.array([np.sqrt((y[i:i+240]**2).mean()) for i in range(0,len(y)-240,120)]);m=e.max();on=np.where(e>m*.012)[0];a=max(0,on[0]*120-240);b=min(len(y),on[-1]*120+240+720)
    y=y[a:b].copy();y[:96]*=np.linspace(0,1,96);y[-480:]*=np.linspace(1,0,480);sf.write(p,y,24000);d=a/24000;print(l["shot"],round(d,3),round((len(y)-b+a)/24000,3),round(l["len"]-len(y)/24000,3))
    l["len"]=len(y)/24000;l["words"]=[[round(max(0,t-d),3),w] for t,w in l["words"]];tot+=l["len"]+l["gap"]
for f in(O/"words.json",H/"words.json"): json.dump(R,open(f,"w"),ensure_ascii=False)
print("total",tot)
