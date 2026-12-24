# Lots quotidiens de Shorts (JG 19/12 2 h 58) : 2 Shorts/jour/compte, rotation des parcours,
# un Short seulement si sa vidéo longue est publique sur YouTube ; TikTok brouillon + Reels Facebook même rythme.
import yaml,re,sys
sys.path.insert(0,'/tmp/gl')
YT={"stat-02":("TxfdRgb3RKc","-phGtwAFBHQ"),"act-01":("iHH4TR42QbQ","WPfvlFGR11A"),"act-02":("1OgxwiL3zNE","3dBfYNBF4ak"),
"act-03":("C6PaazvsHzk","VhXjfUWSRSg"),"proba-01":("K2RCvPfSWAs","m77ZTqzVH6k"),"excel-n1":("uD3LWUqg8po","-27AlyxFztM")}
SORTIE={"stat-02":"2026-12-18","act-01":"2026-12-20","proba-01":"2026-12-21","act-02":"2026-12-23","act-03":"2026-12-25","excel-n1":"2026-12-18"}
BR="claude/project-thread-ewyrj3-fichiers"
def chemin(k,n,l): return f"lot/stat2-shorts/short-{n}-{l}.mp4" if k=="stat-02" else f"lot/shorts/{k}/short-{n}-{l}.mp4"
def legendes(k,l):
    p=f"/tmp/s2/LEGENDES-TIKTOK-{l}.md" if k=="stat-02" else f"/tmp/sh/{k}/shorts-{l}.md"
    t=open(p).read(); parts=re.split(r'^## ',t,flags=re.M)[1:]
    return {i+1:(b.split('\n',1)[0].split('·',1)[1].rsplit('(',1)[0].strip(), b.split('\n',1)[1].strip()) for i,b in enumerate(parts)}
LEG={(k,l):legendes(k,l) for k in ["stat-02","act-01","act-02","act-03","proba-01"] for l in ("fr","en")}
XL={}
for l in ("fr","en"):
    XL[l]=re.findall(r"- Légende : (.+)",open(f"/tmp/xs/{l}/shorts-{l}/shorts-{l}.md").read())
# (jour, short A 11 h 30, short B 17 h 30)
PLAN=[("19",None,("stat-02",2)),("20",("stat-02",3),("act-01",1)),("21",("act-01",2),("proba-01",1)),
("22",("proba-01",2),("stat-02",4)),("23",("proba-01",3),("act-02",1)),("24",("act-01",3),("proba-01",4)),
("25",("act-02",2),("act-03",1)),("26",("act-02",3),("act-03",2))]
# règle : le jour de sortie d'une vidéo longue (FR 10 h, EN 16 h), ses Shorts vont dans le créneau B (17 h 30)
DEJA={("tiktok_fr","proba-01",1),("tiktok_fr","proba-01",2),("tiktok_fr","proba-01",3),("tiktok_en","proba-01",1)}  # brouillons déjà dans la boîte
EXCEL={"19":(2,3),"20":(4,5),"21":(6,7)}
LIEN=("▶ Le cours complet sur YouTube : https://youtu.be/{}","▶ The full lesson on YouTube: https://youtu.be/{}")
HTT={"A":"11:30","B":"17:30"}; HFB={("fr","A"):"11:00",("fr","B"):"17:00",("en","A"):"14:00",("en","B"):"21:00"}
for j,A,B in PLAN:
    date=f"2026-12-{j}"; src={}; pubs=[]
    for slot,s in (("A",A),("B",B)):
        if not s: continue
        k,n=s; assert SORTIE[k]<date or (SORTIE[k]==date and slot=='B'), (k,date)
        for i,l in enumerate(("fr","en")):
            f=f"{k}-s{n}-{l}.mp4"; src[f]={"branche":BR,"chemin":chemin(k,n,l)}
            titre,leg=LEG[(k,l)][n]
            cpt="tiktok_fr" if l=="fr" else "tiktok_en"
            if (cpt,k,n) not in DEJA:
                pubs.append({"id":f"tiktok-{l}-{slot}","plateforme":"tiktok","compte":cpt,"quand":f"{date} {HTT[slot]}","video":f,"legende":leg})
            corps=re.sub(r"(Cours complet[^.]*|Full lesson[^.]*)?: lien dans la bio\.|: link in bio\.","",leg)
            corps=leg.replace("lien dans la bio","lien ci-dessous").replace("link in bio","link below")
            body=leg.rsplit('\n\n',1)
            desc=f"{body[0]}\n\n{LIEN[i].format(YT[k][i])}\n\n{body[1] if len(body)>1 else ''}".strip()
            desc=desc.replace("lien dans la bio","lien ci-dessous").replace("link in bio","link below")
            pubs.append({"id":f"reel-{l}-{slot}","plateforme":"facebook_reel","compte":"facebook_actu_basics" if l=="fr" else "facebook_actu_basics_en","quand":f"{date} {HFB[(l,slot)]}","video":f,"description":desc})
    if j in EXCEL:
        for slot,n in zip("AB",EXCEL[j]):
            f=f"excel-s{n}-fr.mp4"; src[f]={"branche":BR,"chemin":f"lot/excel-shorts/short-0{n}-lecon-{n}-fr.mp4"}
            pubs.append({"id":f"tiktok-excel-{slot}","plateforme":"tiktok","compte":"tiktok_excel","quand":f"{date} {HTT[slot]}","video":f,"legende":XL["fr"][n-1]+"\n\nCours complet du Niveau 1 : lien dans la bio."})
    lot={"lot":f"{date}-shorts","description":f"Shorts du {j}/12 (JG 19/12 : 2 par jour et par compte, parcours en alternance, chaque Short après sa vidéo longue YouTube) : brouillons TikTok + Reels Facebook FR/EN.","fuseau":"Europe/Brussels","sources":src,"publications":pubs}
    yaml.safe_dump(lot,open(f"/tmp/lots/publication/lots/{date}-shorts.yaml","w"),allow_unicode=True,sort_keys=False,width=1000)
    print(date,len(pubs),[p['id']+':'+p['video'] for p in pubs if p['plateforme']=='tiktok'])
