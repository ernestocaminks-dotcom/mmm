"""The narration, cut out of the locked script by program, so that no word can differ. python3 mk.py -> s.json"""
import json,re
S=open("/home/user/mmm/vault/Episodes/Hoshino/Hoshino Script.md").read();rows=[r.split("|") for r in S.splitlines() if re.match(r"\| \d+ \|",r)];txt=[r[2].strip() for r in rows[:13]]
# name, script line, sentence in it, pause after
CUT=[("wins",0,0,.03),("angry",0,1,0.12),("hours",1,0,0.11),("delay",2,0,.08),("cancel",2,1,0.12),("decision",3,0,0.12),("no",4,0,0.07),("pits",4,1,0.12),("float",5,0,0.07),("accidents",5,1,0.16),("few",6,0,.08),("white",6,1,.08),("grooves",6,2,0.11),
("third",7,0,.07),("porsches",7,1,.08),("leads",7,2,0.10),("others",8,0,.08),("mates",8,1,.06),("never",8,2,0.11),("why",9,0,0.16),("anger",9,1,.10),("knew",9,2,0.12),("lap",10,0,.07),("first",10,1,0.14),("press",11,0,0.10),("sooner",11,1,0.10),("tense",11,2,0.13),("people",12,0,0.08),("call",12,1,0)]
L=[]
for n,i,k,g in CUT: p=re.split(r"(?<=[.?])\s+",txt[i]);L.append((n,p[k],g))
assert " ".join(l[1] for l in L)==" ".join(txt),"the cut changes the words"
if __name__=="__main__":
    json.dump({"en":{"voice":"am_puck","speed":1.18,"say":{},"fix":{},"lines":L}},open("s.json","w"));print(sum(len(l[1].split()) for l in L),"words",round(sum(l[2] for l in L),2),"s of air")
