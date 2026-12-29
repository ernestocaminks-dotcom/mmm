"""Alternative takes for the lines the speech recognition misheard. No word changes: only how the voice sounds them. usage: takes.py outdir"""
import sys,json,re,itertools,subprocess,numpy as np,soundfile as sf,onnxruntime as ort,librosa,os
from huggingface_hub import hf_hub_download as hf
from faster_whisper import WhisperModel
O=sys.argv[1];os.makedirs(O,exist_ok=True)
src=open('/tmp/prod/studio/shorts/jimny/voice/voice.py').read().split('wm=WhisperModel')[0]
sys.argv=['x','/tmp/prod/studio/shorts/jimny/voice/s.json','en',O];exec(src)
wm=WhisperModel("small",compute_type="int8",cpu_threads=4)
def say(p,sp=1.18):
    ids=[vocab[c] for c in p if c in vocab]
    a=net.run(None,{"input_ids":np.array([[0,*ids,0]],dtype=np.int64),"style":style[len(ids)],"speed":np.array([sp],dtype=np.float32)})[0].squeeze();a,_=librosa.effects.trim(a,top_db=40);return a/np.abs(a).max()*.85
def hear(a): return ''.join(s.text for s in wm.transcribe(librosa.resample(a,orig_sr=24000,target_sr=16000),language='en',beam_size=5)[0]).strip()
def base(t): return phon(t)
rest=base("X, Hope, built this little four-wheel drive.").split(',',1)[1]
print('orig hope',base("Sadayoshi Ono's company"));print('orig film',base("Then, he says, he saw it on film"));print('orig jimny',base('Jimny'),base('Suzuki Jimny'))
names={'a':"sˌɑdəjˈOʃi ˈOnOz kˈʌmpəni,",'b':"sˌɑdɑjˈoʃi, ˈOnOz kˈʌmpəni,",'c':"sˌɑdɑˈjOʃi ˈOˌnOz kˈʌmpəni,",'d':"sˌɑdəjˈOʃi | ˈOnOz kˈʌmpəni,",'e':"sˌɑdəˈjOʃi—ˈOnOz kˈʌmpəni,",'f':"sɑdɑjˈOʃˌi ˈOnˌOz kˈʌmpəni,"}
for k,v in names.items():
    for sp in (1.18,1.1): a=say(v+rest,sp);sf.write(f'{O}/hope_{k}_{sp}.wav',a,24000);print('hope',k,sp,round(len(a)/24000,2),'|',hear(a),flush=True)
full="he says, he saw it on film, creeping up like a cicada on a tree."
fr=base("X, "+full).split(',',1)[1]
for k,v in {'a':"ðˈɛn,",'b':"ðˈɛn —",'c':"ðˈɛːn,",'d':"ðˈɛn…",'e':"ˈðɛn;"}.items():
    for sp in (1.18,1.08): a=say(v+fr,sp);sf.write(f'{O}/film_{k}_{sp}.wav',a,24000);print('film',k,sp,round(len(a)/24000,2),'|',hear(a),flush=True)
jr=base("Reworked, it becomes the Suzuki X").rsplit(' ',1)[0]
for k,v in {'a':"ʤˈɪmni.",'b':"ʤˈɪmnˌi.",'c':"ʤˈɪmni,"}.items(): a=say(jr+' '+v);sf.write(f'{O}/jimny_{k}.wav',a,24000);print('jimny',k,round(len(a)/24000,2),'|',hear(a),flush=True)
