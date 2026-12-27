import yaml, sys
LOTS="/tmp/lots/publication/lots"
YT={"stat-01":("blZ5TAIsz1s","1oM5-IltPPo"),"stat-03":("9HLhXjJA64Y","UPXeP4ItvU0"),"stat-04":("hUXuJjClMvA","aJD2T5Yk6_4"),
"stat-05":("rzTuPewXx_E","AtJfSdS2lPE"),"stat-06":("laBKHXdDTrE","FOU9qvTjqDc"),"act-01":("iHH4TR42QbQ","WPfvlFGR11A"),
"act-02":("1OgxwiL3zNE","3dBfYNBF4ak"),"act-03":("C6PaazvsHzk","VhXjfUWSRSg"),"act-04":("aPAP2r8B7oQ","MxFJgbb1QTs"),
"act-05":("x-8uUEWO5pQ","1hc9u5e8ad0"),"act-06":("ejNhcP2F2fE","YWAIrPal9YY"),"act-07":("b_27oof9DII","VpP4LYXm3h8"),
"proba-01":("K2RCvPfSWAs","m77ZTqzVH6k"),"excel-n1":("uD3LWUqg8po","-27AlyxFztM"),"excel-n2":("ySTglmykN1U","YmDhKRgsnAQ")}
ACC={
"stat-01":("Population, échantillon, variable : les trois mots à maîtriser avant toute statistique.","Population, sample, variable: the three words to master before any statistics."),
"stat-03":("Observer ou expérimenter ? Facteur de confusion, données manquantes, biais de mesure : apprends à repérer les erreurs qui faussent un chiffre.","Observe or experiment? Confounders, missing data, measurement bias: learn to spot the errors that distort a number."),
"stat-04":("Règle de trois, fractions, notation scientifique : les outils de calcul indispensables, sans sauter une étape.","Proportions, fractions, scientific notation: the essential calculation tools, without skipping a step."),
"stat-05":("Pourcentage ou point de pourcentage ? Et ce graphique, te trompe-t-il ? Les pièges les plus fréquents, démontés un par un.","Percent or percentage point? Is that chart fooling you? The most common traps, taken apart one by one."),
"stat-06":("Tableau de fréquences et histogramme : transformer une liste de données en une image qui parle.","Frequency table and histogram: turn a list of data into a picture that speaks."),
"act-01":("Que fait un actuaire ? Risque, contrat d'assurance et prime pure, expliqués pas à pas.","What do actuaries do? Risk, insurance contracts and pure premium, explained step by step."),
"act-02":("Intérêt simple ou composé ? Comprends comment une somme grandit avec le temps.","Simple or compound interest? See how a sum of money grows over time."),
"act-03":("Combien vaut aujourd'hui une somme promise demain ? Actualisation, taux d'escompte et annuités certaines.","What is money promised tomorrow worth today? Discounting, discount rate and annuities certain."),
"act-04":("6 % par an, est-ce vraiment 6 % ? Taux nominaux, taux effectifs et paiements mensuels.","Is 6% a year really 6%? Nominal rates, effective rates and monthly payments."),
"act-05":("Combien vaut une rente qui ne s'arrête jamais ? Perpétuités et annuités variables, pas à pas.","What is an annuity that never stops worth? Perpetuities and varying annuities, step by step."),
"act-06":("Dans une échéance de prêt, quelle part rembourse vraiment le capital ? Amortissement et taux de rendement.","In a loan payment, how much really repays the loan? Amortization and yield rates."),
"act-07":("Pourquoi le prix d'une obligation baisse-t-il quand les taux montent ? Obligations et courbe des taux.","Why does a bond's price fall when rates rise? Bonds and the yield curve."),
"proba-01":("Univers, événements, probabilité : les bases du hasard, définies proprement et illustrées par des exemples résolus.","Sample space, events, probability: the basics of randomness, properly defined, with solved examples."),
"excel-n1":("Débuter sur Excel de zéro : l'écran, les cellules, la saisie, les formats, l'organisation et ta première formule, avec exercices corrigés.","Start Excel from scratch: the screen, cells, data entry, formats, layout and your first formula, with worked exercises."),
"excel-n2":("SOMME, SI, NB, le $ et les messages d'erreur : les formules Excel essentielles, expliquées pas à pas.","SUM, IF, COUNT, the $ sign and error messages: the essential Excel formulas, step by step.")}
TAGS={"stat":("#Statistiques #Maths #ApprendreEnLigne","#Statistics #Math #LearnOnline"),
"act":("#Actuariat #MathsFinancières #Assurance","#ActuarialScience #FinancialMath #Insurance"),
"proba":("#Probabilités #Maths #ApprendreEnLigne","#Probability #Math #LearnOnline"),
"excel":("#Excel #ExcelDebutant #Bureautique","#Excel #LearnExcel #Spreadsheet")}
FIN=("▶ Le cours complet et gratuit, avec exercices corrigés, sur YouTube : https://youtu.be/{}",
     "▶ The full free lesson, with solved exercises, on YouTube: https://youtu.be/{}")
def caption(k,i):
    return f"{ACC[k][i]}\n\n{FIN[i].format(YT[k][i])}\n\n{TAGS[k.split('-')[0]][i]}"
def yt_lot(k):
    return yaml.safe_load(open(f"{LOTS}/2026-12-{k}.yaml"))
def long_lot(k, pubs, sources, desc):
    return {"lot":f"2026-12-{k}-fbq","description":desc,"fuseau":"Europe/Brussels","sources":sources,"publications":pubs}
def video_pubs(k, plan, comptes=("facebook_actu_basics","facebook_actu_basics_en"), titres=None, sources=None):
    if titres is None:
        y=yt_lot(k); yp={p["langue"]:p for p in y["publications"] if p["plateforme"]=="youtube"}
        titres=(yp["fr"]["titre"],yp["en"]["titre"]); sources={f"{k}-{l}.mp4":y["sources"][f"{k}-{l}.mp4"] for l in ("fr","en")}
    pubs=[]
    for i,(l,quand) in enumerate(zip(("fr","en"),plan)):
        pubs.append({"id":f"facebook-{l}","plateforme":"facebook","compte":comptes[i],"quand":quand,
                     "video":f"{k}-{l}.mp4","titre":titres[i],"description":caption(k,i)})
    return pubs, sources
out=[]
D="Facebook, rythme quotidien (JG 18/12 23 h 54) : légende courte + lien YouTube, pages FR et EN au même niveau chaque jour (DEC-108)."
# Statistique 1 (déjà sur YouTube depuis le 14/12)
art="49189506323/apercu-327-2026-12-manga-stat-01-decrire-une-etude-{l}/2026-12-manga-stat-01-decrire-une-etude/{l}/video.mp4"
src={f"stat-01-{l}.mp4":{"artefact":art.format(l=l)} for l in ("fr","en")}
p,s=video_pubs("stat-01",("2026-12-19 09:00","2026-12-19 15:00"),titres=("Population, échantillon, variables : cours et exercices corrigés | Parcours statistique 1","Population, sample, variables explained with solved exercises | Statistics path 1"),sources=src)
out.append(long_lot("stat-01",p,s,D+" Statistique 1 rattrapée."))
for k,j in (("stat-06",26),("act-04",27),("act-05",28),("act-06",29),("act-07",30)):
    p,s=video_pubs(k,(f"2026-12-{j} 12:30",f"2026-12-{j} 19:30")); out.append(long_lot(k,p,s,D))
# Excel N1 + Shorts leçons (page Excel bilingue)
B="claude/project-thread-ewyrj3-fichiers"
src={f"excel-n1-{l}.mp4":{"branche":B,"chemin":f"lot/excel-n1-{l}.mp4"} for l in ("fr","en")}
p,s=video_pubs("excel-n1",("2026-12-19 13:30","2026-12-19 19:30"),comptes=("facebook_excel","facebook_excel"),
   titres=("Excel pour débutant : cours complet + exercices corrigés (Niveau 1)","Excel for Beginners: Full Course + Worked Exercises (Level 1)"),sources=src)
import re
leg={}
for l in ("fr","en"):
    md=open(f"/tmp/xs/{l}/shorts-{l}/shorts-{l}.md").read()
    leg[l]=re.findall(r"- Légende : (.+)",md)[:7]
plan=[(2,"2026-12-20"),(3,"2026-12-21"),(4,"2026-12-23"),(5,"2026-12-24"),(6,"2026-12-25"),(7,"2026-12-26")]
reels=[("1","en","2026-12-20 10:00")]
for n,d in plan: reels+= [(str(n),"fr",f"{d} 13:30"),(str(n),"en",f"{d} 19:30")]
for n,l,q in reels:
    i=0 if l=="fr" else 1
    txt=leg[l][int(n)-1]
    lien=("▶ Le cours complet du Niveau 1 sur YouTube : https://youtu.be/{}" if i==0 else "▶ The full Level 1 course on YouTube: https://youtu.be/{}").format(YT["excel-n1"][i])
    f=f"excel-short-{n}-{l}.mp4"
    s[f]={"branche":B,"chemin":f"lot/excel-shorts/short-0{n}-lecon-{n}-{l}.mp4"}
    p.append({"id":f"reel-lecon-{n}-{l}","plateforme":"facebook_reel","compte":"facebook_excel","quand":q,"video":f,
              "description":re.sub(r"\s*#.*$","",txt)+"\n\n"+lien+"\n\n"+" ".join(re.findall(r"#\w+",txt))})
out.append(long_lot("excel-n1",p,s,D+" Page Excel : Niveau 1 puis une petite leçon (Reel) par jour, FR et EN."))
for lot in out:
    open(f"{LOTS}/{lot['lot']}.yaml","w").write(yaml.safe_dump(lot,allow_unicode=True,sort_keys=False,width=1000))
    print(lot["lot"],len(lot["publications"]))
# --- 2e vague (après suppression des anciens posts)
out2=[]
for k,j in (("stat-03",19),("act-01",20),("proba-01",21),("stat-04",22),("act-02",23),("stat-05",24),("act-03",25)):
    p,s=video_pubs(k,(f"2026-12-{j} 12:30",f"2026-12-{j} 19:30")); out2.append(long_lot(k,p,s,D))
y=yt_lot("excel-n2"); yp=[p for p in y["publications"] if p["plateforme"]=="youtube"]
src={f"excel-n2-{l}.mp4":y["sources"][f"excel-n2-{l}.mp4"] for l in ("fr","en")}
p,s=video_pubs("excel-n2",("2026-12-22 15:00","2026-12-22 19:30"),comptes=("facebook_excel","facebook_excel"),titres=(yp[0]["titre"],yp[1]["titre"]),sources=src)
out2.append(long_lot("excel-n2",p,s,D+" Page Excel."))
ANG={"004":("EaPpP0j7JFc","2026-12-19 19:00","Are you ready? Yes, I am! Learn TO BE negatives and questions in English, with short answers and lots of practice."),
     "005":("_CMPn4WFMw8","2026-12-20 19:00","I've got, she's got, have you got...? Learn HAVE GOT in English, step by step, with practice.")}
for n,(vid,q,acc) in ANG.items():
    y=yt_lot(f"anglais-a1-{n}"); yp=[p for p in y["publications"] if p["plateforme"]=="youtube"][0]
    f=f"en-a1-{n}.mp4"
    out2.append({"lot":f"2026-12-anglais-a1-{n}-fbq","description":D+" Page JG's Learning English.","fuseau":"Europe/Brussels",
      "sources":{f:y["sources"][f]},"publications":[{"id":"facebook","plateforme":"facebook","compte":"facebook_anglais","quand":q,"video":f,
      "titre":yp["titre"],"description":f"{acc}\n\n▶ The full free lesson on YouTube: https://youtu.be/{vid}\n\n#LearnEnglish #EnglishForBeginners #A1English"}]})
for lot in out2:
    open(f"{LOTS}/{lot['lot']}.yaml","w").write(yaml.safe_dump(lot,allow_unicode=True,sort_keys=False,width=1000))
    print(lot["lot"],len(lot["publications"]))
