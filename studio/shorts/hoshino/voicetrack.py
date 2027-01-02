"""All lines with their breaths in one file, then speech recognition: python3 voicetrack.py"""
import json,pathlib,numpy as np,librosa,soundfile as sf
H=pathlib.Path(__file__).parent;y=[np.zeros(720)]
for l in json.load(open(H/"voice/words.json")): y+=[sf.read(H/f"out/voice/{l['shot']}.wav",dtype="float32")[0],np.zeros(int(l["gap"]*24000))]
y=np.concatenate(y);sf.write(H/"out/voicetrack.wav",y,24000);print(len(y)/24000)
from faster_whisper import WhisperModel
import sys
for m in ("small","medium") if "m" in sys.argv else ("small",):
    s,_=WhisperModel(m,device="cpu",compute_type="int8",cpu_threads=4).transcribe(librosa.resample(y,orig_sr=24000,target_sr=16000),language="en",word_timestamps=True);print(m,"".join(x.text for x in s))
