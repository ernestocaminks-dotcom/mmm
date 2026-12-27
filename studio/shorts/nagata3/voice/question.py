"""Kokoro says "So, will he?" like a statement. This lifts only the melody of the last word so it sounds like a question. python question.py in.wav out.wav   (in.wav: the line at speed 1.0; needs pyworld)"""
import sys,pyworld as w,soundfile as sf,numpy as np,librosa
a,s=sf.read(sys.argv[1]);a=a.astype(float);f,t=w.harvest(a,s,f0_floor=60);sp=w.cheaptrick(a,f,t,s);ap=w.d4c(a,f,t,s)
e=t[np.where(f>0)[0][-1]];m=(f>0)&(t>.58*e);f[m]=np.interp(t[m],[.58*e,.75*e,e],[125,135,190])
y=w.synthesize(f,sp,ap,s)[:int((e+.03)*s)];k=int(.05*s);y[-k:]*=np.linspace(1,0,k);y,_=librosa.effects.trim(y,top_db=38);sf.write(sys.argv[2],y/abs(y).max()*.8,s)
