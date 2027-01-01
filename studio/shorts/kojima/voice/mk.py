"""The narration, cut out of the locked script by program, so that no word can differ. python3 mk.py -> s.json"""
import json,re
S=open("/tmp/next/Kojima Script.md").read();rows=[r.split("|") for r in S.splitlines() if re.match(r"\| \d+ \|",r)];txt=[r[2].strip() for r in rows[:15]]
# name, script line, piece (number of sentences is fixed by the cut marks), pause after
CUT=[("race",0,0,.05),("friday",0,1,.10),("unhurt",1,0,.06),("wreck",1,1,.12),("fourth",2,0,.16),("spare",3,0,.08),("visit",3,1,.10),("sheet",3,2,.16),("over",4,0,.16),("help",5,0,.06),("unpaid",5,1,.14),("nights",6,0,.16),("forty",7,0,.14),
("notice",8,0,.06),("years",8,1,.20),("tenth",9,0,.06),("rain",9,1,.10),("straight",10,0,.12),("last",11,0,.16),("leak",12,0,.20),("didnt",13,0,.12),("knew",13,1,.10),("refuse",13,2,.16),("you",14,0,0)]
L=[]
for n,i,k,g in CUT: p=re.split(r"(?<=[.?])\s+",txt[i]);L.append((n,p[k],g))
assert " ".join(l[1] for l in L)==" ".join(txt),"the cut changes the words"
if __name__=="__main__":
    json.dump({"en":{"voice":"am_puck","speed":1.18,"say":{"Kyoto":"Kee-oh-toh"},"fix":{},"lines":L}},open("s.json","w"));print(sum(len(l[1].split()) for l in L),"words",sum(l[2] for l in L),"s of air");[print(l) for l in L]
