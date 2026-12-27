import yaml
YT={1:"xe40vgH8LIg",2:"oAQp3JLnS2o",3:"4d4WF3NKbKw",4:"EaPpP0j7JFc",5:"_CMPn4WFMw8"}
CAP={1:("“I have 25 years”? Almost! Age uses TO BE: I'm 25. 🗣️\nI am · you are · he/she/it is · we are · they are.","How old are you? Answer with “I'm…” below 👇","#learnenglish #englishgrammar #tobe #englishforbeginners #A1english"),
2:("“I call myself Lucas”? Almost! Say: I'm Lucas / My name is Lucas. 👋\nHello, hi, good morning… which greeting when?","Introduce yourself in one sentence below 👇","#learnenglish #speakenglish #englishforbeginners #greetings #A1english"),
3:("“Fiveteen”? Almost! It's FIFTEEN. 🔢\nNumbers 0 to 20, with the spelling traps: eight, two, one.","Write your favourite number in letters below 👇","#learnenglish #englishnumbers #englishforbeginners #vocabulary #A1english"),
4:("“Yes, I'm”? Almost! Say: Yes, I am. ✅\nTO BE in negatives and questions: no “do” needed!","Are you ready? Answer with a short answer below 👇","#learnenglish #englishgrammar #tobe #englishforbeginners #A1english"),
5:("“She have got a car”? Almost! Say: She has got a car / She's got a car. 🚗\nHAVE GOT simply means “have”.","What have you got in your bag? Tell us below 👇","#learnenglish #englishgrammar #havegot #englishforbeginners #A1english")}
PLAN={"19":[(1,"A"),(2,"B")],"20":[(3,"A"),(4,"B")],"21":[(5,"A")]}
BR="claude/project-thread-ewyrj3-fichiers"
for j,items in PLAN.items():
    src={};pubs=[]
    for n,slot in items:
        f=f"en-a1-00{n}-short.mp4"; src[f]={"branche":BR,"chemin":f"lot/anglais-manga/a1-00{n}-short.mp4"}
        a,q,t=CAP[n]
        pubs.append({"id":f"tiktok-anglais-{slot}","plateforme":"tiktok","compte":"tiktok_anglais","quand":f"2026-12-{j} {'11:30' if slot=='A' else '17:30'}","video":f,
                     "legende":f"{a}\n\n{q}\n\nFull lesson on YouTube: JG's Learning English (link in bio)\n\n{t}"})
        pubs.append({"id":f"reel-anglais-{slot}","plateforme":"facebook_reel","compte":"facebook_anglais","quand":f"2026-12-{j} {'11:00' if slot=='A' else '17:00'}","video":f,
                     "description":f"{a}\n\n{q}\n\n▶ The full free lesson on YouTube: https://youtu.be/{YT[n]}\n\n{t}"})
    lot={"lot":f"2026-12-{j}-shorts-anglais","description":f"Shorts manga de JG's Learning English du {j}/12 (JG 19/12 : versions manga uniquement, 2 par jour, chaque Short après sa leçon sur YouTube) : brouillon TikTok + Reel Facebook.","fuseau":"Europe/Brussels","sources":src,"publications":pubs}
    yaml.safe_dump(lot,open(f"/tmp/lots/publication/lots/2026-12-{j}-shorts-anglais.yaml","w"),allow_unicode=True,sort_keys=False,width=1000)
