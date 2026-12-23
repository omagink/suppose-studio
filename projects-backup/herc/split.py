import json,re
DARK="kill|dies|dead|died|madness|poison|burn|worst|gone|darkest|destroy|brutal|slave".split("|")
HYPE="And squeeze|bare hands|two grow back|whole sky|entire sky|thunder|twist|god\.|Now I want|Labour one|Labour twelve|eight months old".split("|")
FIX={"Alcmene":"Alk-mee-nee","Amphitryon":"Am-fit-ree-on","Eurystheus":"Your-iss-thee-us","Iphicles":"If-ih-kleez","Cithaeron":"Kith-air-on","Megara":"Meg-ah-ra","Iolaus":"Eye-oh-lay-us","Augeas":"Aw-jee-as","Diomedes":"Dye-oh-mee-deez","Hippolyta":"Hip-pol-ih-ta","Geryon":"Jeer-ee-on","Hesperides":"Hes-per-ih-deez","Cerberus":"Sir-ber-us","Omphale":"Om-fah-lee","Deianira":"Day-ah-nye-ra","Nessus":"Ness-us","Oeta":"Ee-ta","Philoctetes":"Fill-ok-tee-teez","Hebe":"Hee-bee","Heracles":"Hair-ah-kleez","Thebes":"Theebz"}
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
