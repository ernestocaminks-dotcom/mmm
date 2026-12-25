import sys,os;from PIL import Image
b=sys.argv[1];L=[(a.split(':')[0],int(f)) for a in sys.argv[3:] for f in a.split(':')[1].split(',')];L=[x for x in L if os.path.exists(f'{b}/{x[0]}/{x[1]:04d}.jpg')]
c=6;S=Image.new('RGB',(c*320,-(-len(L)//c)*569))
for i,(s,f) in enumerate(L): S.paste(Image.open(f'{b}/{s}/{f:04d}.jpg').resize((320,569)),(i%c*320,i//c*569))
S.save(sys.argv[2],quality=88);print(len(L))
