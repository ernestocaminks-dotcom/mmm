"""Turns a GLB into the small file nagata1_model.h reads: python glb2mdl.py in.glb out.mdl length [turn_degrees] [texture_px]
Centres the model, stands it on y = 0, scales it to `length` metres along x. Prints size and triangle count."""
import sys,json,struct,io,numpy as np
from PIL import Image
CT={5120:"i1",5121:"u1",5122:"<i2",5123:"<u2",5125:"<u4",5126:"<f4"};NC={"SCALAR":1,"VEC2":2,"VEC3":3,"VEC4":4,"MAT4":16}
def load(p):
    b=open(p,"rb").read();assert b[:4]==b"glTF","not a GLB";o=12;J=B=None
    while o<len(b):
        n,t=struct.unpack_from("<I4s",b,o);d=b[o+8:o+8+n];o+=8+n
        if t==b"JSON": J=json.loads(d)
        elif t==b"BIN\0": B=d
    return J,B
def acc(J,B,i):
    a=J["accessors"][i];v=J["bufferViews"][a["bufferView"]];dt=np.dtype(CT[a["componentType"]]);k=NC[a["type"]];st=v.get("byteStride") or dt.itemsize*k;o=v.get("byteOffset",0)+a.get("byteOffset",0)
    r=np.lib.stride_tricks.as_strided(np.frombuffer(B,dt,offset=o,count=((a["count"]-1)*st)//dt.itemsize+k),(a["count"],k),(st,dt.itemsize)).copy()
    if a.get("normalized"): r=np.maximum(r.astype("f4")/np.iinfo(dt).max,-1)
    return r
def mat(n):
    if "matrix" in n: return np.array(n["matrix"],float).reshape(4,4).T
    x,y,z,w=n.get("rotation",[0,0,0,1]);R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    M=np.eye(4);M[:3,:3]=R*np.array(n.get("scale",[1,1,1]));M[:3,3]=n.get("translation",[0,0,0]);return M
def main(src,dst,length,turn=0,px=2048):
    J,B=load(src);P,Nn,U,I=[],[],[],[];tex=[None];base=0
    def walk(i,M):
        nonlocal base
        n=J["nodes"][i];M=M@mat(n)
        if "mesh" in n:
            for q in J["meshes"][n["mesh"]]["primitives"]:
                assert not q.get("extensions"),"compressed mesh: export without Draco";a=q["attributes"];p=acc(J,B,a["POSITION"]).astype(float)
                idx=acc(J,B,q["indices"]).ravel().astype("u4") if "indices" in q else np.arange(len(p),dtype="u4")
                if "NORMAL" in a: nn=acc(J,B,a["NORMAL"]).astype(float)
                else:
                    nn=np.zeros_like(p);T=p[idx.reshape(-1,3)];f=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
                    for k in range(3): np.add.at(nn,idx.reshape(-1,3)[:,k],f)
                P.append(p@M[:3,:3].T+M[:3,3]);nn=nn@np.linalg.inv(M[:3,:3]);Nn.append(nn/np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9))
                U.append(acc(J,B,a["TEXCOORD_0"]).astype(float) if "TEXCOORD_0" in a else np.zeros((len(p),2)));I.append(idx+base);base+=len(p)
                t=J.get("materials",[{}])[q.get("material",0)].get("pbrMetallicRoughness",{}).get("baseColorTexture") if J.get("materials") else None
                if t and tex[0] is None:
                    im=J["images"][J["textures"][t["index"]]["source"]];v=J["bufferViews"][im["bufferView"]];o=v.get("byteOffset",0);tex[0]=Image.open(io.BytesIO(B[o:o+v["byteLength"]])).convert("RGB")
        for c in n.get("children",[]): walk(c,M)
    for r in J["scenes"][J.get("scene",0)]["nodes"]: walk(r,np.eye(4))
    P,Nn,U,I=map(np.concatenate,(P,Nn,U,I));a=np.radians(turn);R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);P=P@R.T;Nn=Nn@R.T
    lo,hi=P.min(0),P.max(0);P=(P-[(lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2])*(length/(hi[0]-lo[0]))
    im=(tex[0] or Image.new("RGB",(4,4),"white"));im=im.resize((min(px,im.width),)*2,Image.LANCZOS) if im.width>px else im
    V=np.hstack([P,Nn,U[:,:1],1-U[:,1:]]).astype("<f4")
    with open(dst,"wb") as f: f.write(b"MDL1"+struct.pack("<4I",len(V),len(I),im.width,im.height));f.write(V.tobytes());f.write(I.astype("<u4").tobytes());f.write(im.convert("RGBA").tobytes())
    print("size",(P.max(0)-P.min(0)).round(2),"triangles",len(I)//3,"texture",im.size)
if __name__=="__main__": a=sys.argv;main(a[1],a[2],float(a[3]),float(a[4]) if len(a)>4 else 0,int(a[5]) if len(a)>5 else 2048)
