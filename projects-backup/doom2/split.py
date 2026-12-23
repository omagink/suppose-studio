import json,re
DARK="dies|dead|death|kill|killed|sacrific|gone|destroy|wiped|revenge|lost|died|punish|horrible|hurt".split("|")
HYPE="Spoiler|Still here|Seriously|insane|first red flag|Tony Stark\\.|Doctor Doom\\.|Nomad|Okay|Now I want".split("|")
FIX={"Haazareth":"Hazareth","Shang-Chi":"Shang Chee","Cerebro":"Serebro","Latveria":"Lat-veria","Yelena":"Yeh-lena"}
L=[];ch=None
for raw in open("script.txt"):
    s=raw.strip()
    if not s: continue
    m=re.match(r"\[(\w+)\s*(.*)\]",s)
    if m: ch=(m.group(1)+" "+m.group(2)).strip(); continue
    sents=re.split(r"(?<=[.?!])\s+",s); cur=""
    for x in sents:
        if cur and len((cur+" "+x).split())>24: L.append(cur); cur=x
        else: cur=(cur+" "+x).strip()
    if cur: L.append(cur)
    for i in range(len(L)):
        if isinstance(L[i],str):
            t=L[i]; tt=t
            for a,b in FIX.items(): tt=tt.replace(a,b)
            ex=.95 if any(re.search(h,t) for h in HYPE) else (.65 if any(d in t.lower() for d in DARK) else .8)
            L[i]={"ch":ch,"t":tt,"show":t,"ex":ex}
json.dump(L,open("lines.json","w"),indent=0)
print(len(L),sum(len(x['t'].split()) for x in L))
