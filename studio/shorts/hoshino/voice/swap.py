"""Second choice of two lines, after trim.py: trims the take, keeps length + gap of the slot, so no cut moves. python3 swap.py leads=1 anger=8"""
import sys,json,pathlib
pk=sys.argv[1:];H=pathlib.Path(__file__).resolve().parent;__file__=str(H/"takes.py");sys.argv=["x","ph"];exec((H/"takes.py").read_text().split('if cmd=="ph"')[0])
q="wˈʌn ʤˌæpənˈiz mˌæɡəzˈin sˈɛz "
NEW={"leads":[("hi lˈidz.",.95),("hi lˈidz.",.88),("hi lˈidz!",1.0),("hi lˈiːdz.",.95),("hi lˈidz,",1.0)],"anger":[(q+"hi dɹˈOv ˌɔn ɪn ˈæŋɡəɹ.",1.14),(q+"hi dɹˈOv ˈɔn ɪn ˈæŋɡəɹ.",1.16),(q+"hi dɹˈOv ˈɔn ˌɪn ˈæŋɡəɹ.",1.25)]}
R=json.load(open(f"{O}/words.json"))
for p in pk:
    k,i=p.split("=");y=say([NEW[k][int(i)]]);e=np.array([np.sqrt((y[j:j+240]**2).mean()) for j in range(0,len(y)-240,120)]);on=np.where(e>e.max()*.012)[0];a=max(0,on[0]*120-240);b=min(len(y),on[-1]*120+960);y=y[a:b].copy();y[:96]*=np.linspace(0,1,96);y[-480:]*=np.linspace(1,0,480)
    r=next(r for r in R if r["shot"]==k);slot=r["len"]+r["gap"];ws=hear(y);ref=T[k].split();print(k,[w.word for w in ws],"len",len(y)/24000,"slot",slot)
    if len(ws)==len(ref): r["words"]=[[0. if j==0 else round(max(0,float(w.start)-.375),3),x] for j,(w,x) in enumerate(zip(ws,ref))]
    r["len"]=len(y)/24000;r["gap"]=slot-r["len"];sf.write(f"{O}/{k}.wav",y,24000);print(r)
for f in(f"{O}/words.json",H/"words.json"): json.dump(R,open(f,"w"),ensure_ascii=False)
