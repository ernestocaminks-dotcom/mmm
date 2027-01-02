"""Speech recognition of the finished mix, to compare with the locked script: python3 hear.py [file]"""
import sys,librosa
from faster_whisper import WhisperModel
y=librosa.load(sys.argv[1] if len(sys.argv)>1 else "out/mix.wav",sr=16000)[0]
s,_=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2).transcribe(y,language="en");print(" ".join(x.text for x in s))
