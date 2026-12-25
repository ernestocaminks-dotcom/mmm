"""What is popular on YouTube Shorts, read from public pages: no key, no credits."""
import re,json,sys,urllib.request
H={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36","Accept-Language":"en-US,en;q=0.9","Cookie":"SOCS=CAI; CONSENT=YES+1"}
CTX={"context":{"client":{"clientName":"WEB","clientVersion":"2.20251201.01.00","hl":"en","gl":"US"}}}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read().decode("utf8","ignore")
def post(ep,b): return json.loads(urllib.request.urlopen(urllib.request.Request("https://www.youtube.com/youtubei/v1/"+ep+"?prettyPrint=false",data=json.dumps({**CTX,**b}).encode(),headers={**H,"Content-Type":"application/json"}),timeout=40).read())
def walk(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield b
            yield from walk(b,k)
    elif isinstance(o,list):
        for b in o: yield from walk(b,k)
def num(s):
    m=re.search(r"([\d.,]+)\s*(thousand|million|billion|K|M|B)?\s+views",s);
    if not m: return 0
    return float(m[1].replace(",",""))*{"thousand":1e3,"K":1e3,"million":1e6,"M":1e6,"billion":1e9,"B":1e9}.get(m[2],1)
def shorts(o): return [(num(x.get("accessibilityText","")),x.get("accessibilityText","").rsplit(", ",1)[0],x["entityId"][-11:]) for x in walk(o,"shortsLockupViewModel")]
def page(u):
    h=get(u);m=re.search(r"var ytInitialData = (\{.*?\});</script>",h);return json.loads(m[1])
def channel(h):
    d=page(f"https://www.youtube.com/{h}/shorts");new=shorts(d);pop=[]
    for c in walk(d,"chipViewModel"):
        if c.get("text")=="Popular":
            for t in walk(c,"continuationCommand"): pop=shorts(post("browse",{"continuation":t["token"]}));break
    sub=next((x for x in re.findall(r'"content":"([\d.]+[KMB]? subscribers)"',json.dumps(d))),"?");return sub,new,pop
def search(q): return post("search",{"query":q,"params":"EgIYAQ%3D%3D"})

if __name__ == "__main__":          # python popular.py "topic" ["topic" ...] : how crowded a topic is and what its best Shorts did
    for q in sys.argv[1:]:
        V = {}
        for p in ("EgIQCQ%3D%3D", "EgQIBRAB"):
            try:
                for v, t, i in shorts(post("search", {"query": q, "params": p})): V[i] = (v, t, i)
            except Exception as e: print("search failed:", e)
        r = sorted(V.values(), reverse=True); v = [x[0] for x in r]
        print("##", q, "| n", len(v), "median", f"{v[len(v)//2]:,.0f}" if v else 0, "over 1M", sum(a >= 1e6 for a in v))
        for x in r[:6]: print("    ", f"{x[0]:,.0f}", x[1][:90], x[2])
