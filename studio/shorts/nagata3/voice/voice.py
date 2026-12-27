"""Voice for one language, one wav per line plus words.json. usage: python voice.py script.json lang outdir"""
import sys,json,re,difflib,subprocess,numpy as np,soundfile as sf,onnxruntime as ort,librosa
from huggingface_hub import hf_hub_download as hf
from faster_whisper import WhisperModel
S=json.load(open(sys.argv[1]));L=sys.argv[2];O=sys.argv[3];D=S[L];R="onnx-community/Kokoro-82M-v1.0-ONNX"
import os;os.makedirs(O,exist_ok=True)
vocab=json.load(open(hf(R,"tokenizer.json")))["model"]["vocab"];so=ort.SessionOptions();so.intra_op_num_threads=2
net=ort.InferenceSession(hf(R,"onnx/model.onnx"),so);style=np.fromfile(hf(R,f"voices/{D['voice']}.bin"),dtype=np.float32).reshape(-1,1,256)
MAP={"a^ɪ":"I","a^ʊ":"W","d^ʒ":"ʤ","e^ɪ":"A","t^ʃ":"ʧ","ɔ^ɪ":"Y","o^ʊ":"O","ə^ʊ":"O","s^s":"S","ʔˌn̩":"tn","ʔn":"tn","ʔ":"t","ʲ":"","ɚ":"əɹ","r":"ɹ" if L=="en" else "r","x":"x","ɬ":"l","ɐ":"ə" if L=="en" else "ɐ","ɜːɹ":"ɜɹ","ɜː":"ɜɹ","ɪə":"iə","ː":"" if L=="en" else "ː"}
def phon(t):
    for a,b in D.get("say",{}).items(): t=t.replace(a,b)
    out=[]
    for part in re.findall(r"[^,.;:!?¿¡…]+|[,.;:!?¿¡…]",t):
        if re.fullmatch(r"[,.;:!?¿¡…]",part): out.append(part);continue
        p=subprocess.run(["espeak-ng","-q","--ipa=3" if False else "--ipa","--tie=^","-v","en-us" if L=="en" else "es-419",part],capture_output=True,text=True).stdout.strip().replace("\n"," ")
        for k in sorted(MAP,key=len,reverse=True): p=p.replace(k,MAP[k])
        out.append((" " if out else "")+p.replace("^",""))
    p="".join(out)
    for a,b in D.get("fix",{}).items(): p=p.replace(a,b)   # sounds espeak gets wrong for this voice
    return p
wm=WhisperModel("medium" if L=="en" and os.environ.get("WM") else "small",compute_type="int8",cpu_threads=4);n=lambda w:re.sub(r"[^\wáéíóúñ]","",w.lower());res=[]
for name,text,gap,*_ in D["lines"]:
    ids=[vocab[c] for c in phon(text) if c in vocab]
    a=net.run(None,{"input_ids":np.array([[0,*ids,0]],dtype=np.int64),"style":style[len(ids)],"speed":np.array([D["speed"]],dtype=np.float32)})[0].squeeze()
    a,_=librosa.effects.trim(a,top_db=40);a=a/np.abs(a).max()*.85;sf.write(f"{O}/{name}.wav",a,24000)
    seg=[w for s in wm.transcribe(librosa.resample(a,orig_sr=24000,target_sr=16000),language=L,word_timestamps=True)[0] for w in s.words]
    ref=text.split();st=[None]*len(ref)
    for b in difflib.SequenceMatcher(None,[n(x) for x in ref],[n(w.word) for w in seg]).get_matching_blocks():
        for k in range(b.size): st[b.a+k]=float(seg[b.b+k].start)
    st[0]=0.;kn=[k for k,v in enumerate(st) if v is not None];st=np.maximum.accumulate(np.interp(range(len(ref)),kn+[len(ref)],[st[k] for k in kn]+[len(a)/24000]))
    res.append({"shot":name,"len":len(a)/24000,"gap":gap,"words":[[round(float(t),3),w] for t,w in zip(st,ref)]})
    print(f"{name:8} {len(a)/24000:5.2f}s | {''.join(w.word for w in seg)}")
json.dump(res,open(f"{O}/words.json","w"),ensure_ascii=False);print(L,"total",round(sum(r["len"]+r["gap"] for r in res),1))
