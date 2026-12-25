import sys,os,glob
a,b=sys.argv[1:3]
for d in os.listdir(a):
    F=sorted(glob.glob(f"{a}/{d}/*.jpg")); os.makedirs(f"{b}/{d}",exist_ok=True); n=[int(f[-8:-4]) for f in F]
    for i in range(110):
        k=max(j for j,x in enumerate(n) if x<=i); t=f"{b}/{d}/{i:04d}.jpg"
        if os.path.lexists(t): os.remove(t)
        os.symlink(F[k],t)
