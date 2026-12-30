# Fiches de synthèse du soir : modèles du 29/12/2026, une fiche par chaîne.
# Génère des pages HTML 1080 × 1350 (4:5), rendues en JPEG par rendu.js (Playwright + KaTeX).
import os, sys, json, re

ICI = os.path.dirname(os.path.abspath(__file__))
KATEX = "" + os.environ.get("KATEX_DIST", "/tmp/fiches/node_modules/katex/dist") + ""

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased}
.katex{font-size:1.05em}
"""

def page(css, corps, notiktok=True):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{KATEX}/katex.min.css">
<script src="file://{KATEX}/katex.min.js"></script>
<script src="file://{KATEX}/contrib/auto-render.min.js"></script>
<style>{BASE_CSS}{css}</style></head><body>{corps}
<script>renderMathInElement(document.body,{{delimiters:[{{left:'\\\\(',right:'\\\\)',display:false}}],throwOnError:true}});
document.fonts.ready.then(()=>{{document.body.dataset.pret='1'}});</script></body></html>"""

# ---------------------------------------------------------------- Actu-Basics (FR et EN)
AB_CSS = """
body{background:radial-gradient(1200px 700px at 85% -10%,#1d3357 0%,#0B1526 55%) #0B1526;color:#F5F3EE;padding:56px 64px 0}
.kick{display:flex;justify-content:flex-start;gap:22px;align-items:center;font-weight:700;letter-spacing:.12em;font-size:24px;color:#F2B134}
.kick .date{color:#9fb0c8;letter-spacing:.06em}
h1{font-family:'Inter Display','Inter';font-weight:800;font-size:58px;line-height:1.06;margin-top:18px;width:760px}
h1 em{font-style:normal;color:#F2B134}
.perso{position:absolute;right:46px;top:52px;width:196px}
.carte{background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.10);border-radius:24px;padding:18px 30px;margin-top:16px}
.carte h2{font-size:28px;font-weight:800;color:#F2B134;letter-spacing:.02em;display:flex;gap:14px;align-items:center}
.carte h2 .n{background:#F2B134;color:#0B1526;border-radius:50%;width:40px;height:40px;display:inline-flex;align-items:center;justify-content:center;font-size:24px}
.f{font-size:36px;margin-top:12px;color:#fff}
.ex{font-size:28px;line-height:1.38;color:#d9dfe8;margin-top:10px}
.ex b{color:#fff}
.ex .r{color:#F2B134;font-weight:800}
.piege{margin-top:18px;border-left:8px solid #E5484D;background:rgba(229,72,77,.10);border-radius:0 18px 18px 0;padding:16px 26px;font-size:28px;line-height:1.38}
.piege b{color:#ff8a8d}
.pied{position:absolute;left:0;right:0;bottom:0;height:150px;background:#08101d;display:flex;align-items:center;padding:0 64px;gap:28px;border-top:3px solid #F2B134}
.pied img{width:118px;height:118px}
.pied .cta{font-size:31px;font-weight:800;line-height:1.25}
.pied .cta span{display:block;font-size:24px;font-weight:500;color:#9fb0c8;margin-top:4px}
.sans-logo .pied img{display:none}
"""

def typo(x):
    x = re.sub(r"(\d) (\d)", "\\1\u202f\\2", x)
    x = re.sub(r"(\d) (€|%)", "\\1\u00a0\\2", x)
    x = re.sub(r"(Échéance) (\d)", "\\1\u00a0\\2", x)
    return x.replace(" :", "\u00a0:").replace(" ;", "\u00a0;").replace(" ?", "\u00a0?").replace(" = ", "\u00a0=\u00a0").replace("« ", "«\u00a0").replace(" »", "\u00a0»")

def ab(L):
    fr = L == "fr"
    t = {
        "kick": "PARCOURS ACTUARIEL · 6" if fr else "ACTUARIAL PATH · 6",
        "date": "FICHE RÉSUMÉ · 29/12" if fr else "SUMMARY SHEET · DEC 29",
        "h1": "Prêts, amortissement et <em>taux de rendement</em>" if fr else "Loans, amortization and <em>yield rates</em>",
        "s1": "L'échéance constante" if fr else "The level payment",
        "f1": r"\(L = P \times a_{\overline{n}|}\quad\text{avec}\quad a_{\overline{n}|}=\dfrac{1-(1+i)^{-n}}{i}\)" if fr else
              r"\(L = P \times a_{\overline{n}|}\quad\text{with}\quad a_{\overline{n}|}=\dfrac{1-(1+i)^{-n}}{i}\)",
        "e1": "10 000 € à 6 % en 5 échéances : \\(a_{\\overline{5}|}=4{,}212364\\), donc <span class='r'>P = 2 373,96 €</span> (et non 2 000 €)." if fr else
              "€10,000 at 6% in 5 payments: \\(a_{\\overline{5}|}=4.212364\\), so <span class='r'>P = €2,373.96</span> (not €2,000).",
        "s2": "Intérêts et solde restant dû" if fr else "Interest and outstanding balance",
        "f2": r"\(I_k = i \times B_{k-1}\qquad B_k = P \times a_{\overline{n-k}|}\)",
        "e2": "Échéance 1 : 600,00 € d'intérêts, 1 773,96 € de capital. Échéance 5 : 134,38 € et 2 239,59 €. Solde après 2 échéances : <span class='r'>6 345,63 €</span>." if fr else
              "Payment 1: €600.00 interest, €1,773.96 principal. Payment 5: €134.38 and €2,239.59. Balance after 2 payments: <span class='r'>€6,345.63</span>.",
        "s3": "Valeur actuelle nette et taux de rendement interne" if fr else "Net present value and internal rate of return",
        "f3": r"\(\mathrm{VAN}(j)=\sum_{t} C_t \times (1+j)^{-t}\qquad \mathrm{TRI} : \mathrm{VAN}=0\)" if fr else
              r"\(\mathrm{NPV}(j)=\sum_{t} C_t \times (1+j)^{-t}\qquad \mathrm{IRR}: \mathrm{NPV}=0\)",
        "e3": "−1 000 €, puis +600 € et +600 € : VAN à 10 % = <span class='r'>41,32 €</span>, TRI = <span class='r'>13,07 %</span>." if fr else
              "−€1,000, then +€600 and +€600: NPV at 10% = <span class='r'>€41.32</span>, IRR = <span class='r'>13.07%</span>.",
        "piege": "<b>Piège :</b> les intérêts portent sur ce qui reste dû, pas sur le prêt de départ. Échéance 3 : 0,06 × 6 345,63 = 380,74 €, pas 600 €." if fr else
                 "<b>Trap:</b> interest is charged on what is still owed, not on the original loan. Payment 3: 0.06 × 6,345.63 = €380.74, not €600.",
        "cta": "Abonne-toi : une nouvelle leçon chaque jour" if fr else "Subscribe: a new lesson every day",
        "cta2": "Actu-Basics · Éveiller par les chiffres." if fr else "Actu-Basics · Enlightening through numbers.",
        "logo": "logo-dark.png" if fr else "logo-dark-en.png",
    }
    if fr:
        t = {k: (typo(v) if k in ("e1", "e2", "e3", "piege", "cta", "h1") else v) for k, v in t.items()}
    def carte(n, s, f, e):
        return f"<div class='carte'><h2><span class='n'>{n}</span>{s}</h2><div class='f'>{f}</div><div class='ex'>{e}</div></div>"
    corps = f"""<div class="kick"><span>{t['kick']}</span><span class="date">{t['date']}</span></div>
<h1>{t['h1']}</h1><img class="perso" src="img/marvette-pouce.png">
{carte(1, t['s1'], t['f1'], t['e1'])}{carte(2, t['s2'], t['f2'], t['e2'])}{carte(3, t['s3'], t['f3'], t['e3'])}
<div class="piege">{t['piege']}</div>
<div class="pied"><img src="img/{t['logo']}"><div class="cta">🔔 {t['cta']}<span>{t['cta2']}</span></div></div>"""
    return page(AB_CSS, corps)

# ---------------------------------------------------------------- Excel (FR)
XL_CSS = AB_CSS + """
body{background:radial-gradient(1100px 700px at 90% -10%,#123a2c 0%,#0B1526 58%) #0B1526}
.kick{color:#33C481}
h1 em{color:#33C481}
.ligne{display:grid;grid-template-columns:230px 1fr;gap:22px;align-items:center;background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.10);border-radius:20px;padding:18px 24px;margin-top:16px}
.code{font-family:'DejaVu Sans Mono',monospace;font-weight:700;font-size:36px;color:#ff8a8d;background:#fff1f1;color:#C42B1C;border:3px solid #C42B1C;border-radius:10px;text-align:center;padding:10px 0}
.code.ok{color:#0B1526;background:#e8edf3;border-color:#9fb0c8}
.txt{font-size:27px;line-height:1.35;color:#d9dfe8}
.txt b{color:#fff}
.formule{font-family:'DejaVu Sans Mono',monospace;color:#33C481;font-weight:700;white-space:nowrap}
.piege{margin-top:20px}
.pied{border-top-color:#33C481}
.perso{width:168px;top:66px;right:54px}
.ligne{margin-top:20px}
"""

def excel():
    def l(code, cause, fix, ok=False):
        return f"<div class='ligne'><div class='code{' ok' if ok else ''}'>{code}</div><div class='txt'><b>{cause}</b><br>{fix}</div></div>"
    corps = f"""<div class="kick"><span>EXCEL · NIVEAU 2 · COMPÉTENCE 6</span><span class="date">FICHE RÉSUMÉ · 29/12</span></div>
<h1>Les erreurs d'Excel : <em>lire le code, corriger la cause</em></h1><img class="perso" src="img/john-prof-montre.png">
{l('#DIV/0!', 'Division par zéro ou par une cellule vide.', "Tester d'abord : <span class='formule'>=SI(C5=0;\"\";B5/C5)</span>")}
{l('#NOM?', 'Nom de fonction mal écrit, ou texte sans guillemets.', "<span class='formule'>=SOMM(B2:B6)</span> → <span class='formule'>=SOMME(B2:B6)</span>")}
{l('#VALEUR!', 'Du texte dans un calcul : « 3600 euros ».', 'Retaper 3600 seul, puis appliquer le format monétaire.')}
{l('#REF!', 'La formule cite une cellule supprimée.', 'Refaire la référence.')}
{l('#####', "Ce n'est pas une erreur.", "La colonne est trop étroite : il suffit de l’élargir.", ok=True)}
<div class="piege"><b>Piège :</b> SIERREUR cache tout. <span class='formule' style='color:#fff'>=SIERREUR(SOMM(B2:B6);0)</span> affiche 0 sans alerte. Corrige d'abord la formule ; SIERREUR, seulement pour une erreur prévue.</div>
<div class="pied"><img src="img/icone-carree-excel-dark-1024.png" style="border-radius:18px"><div class="cta">🔔 Abonne-toi : Excel, du débutant à l'expert<span>Actu-Basics · Éveiller par les chiffres.</span></div></div>"""
    return page(XL_CSS, typo(corps))

# ---------------------------------------------------------------- JG's Learning English
EN_CSS = """
body{background:linear-gradient(160deg,#1c4d40 0%,#0d2f27 55%,#0a241e 100%);color:#F6F1E6;padding:56px 64px 0}
.tag{display:inline-block;background:#C9A24A;color:#0d2f27;font-weight:800;letter-spacing:.12em;font-size:24px;border-radius:40px;padding:12px 28px}
.date{float:right;color:#cfd8cf;font-weight:700;letter-spacing:.1em;font-size:24px;margin-top:12px}
h1{font-family:'DejaVu Serif',serif;font-weight:700;font-size:56px;line-height:1.12;margin-top:30px}
h1 em{font-style:normal;color:#C9A24A}
.grille{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:28px}
.c{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:18px;text-align:center;padding:18px 6px}
.c .s{font-size:24px;color:#cfd8cf}
.c .p{font-family:'DejaVu Serif',serif;font-size:48px;font-weight:700;color:#C9A24A;margin-top:2px}
.c .fr{font-size:21px;color:#9fb5a8;margin-top:2px;font-style:italic}
.regle{margin-top:26px;font-size:31px;line-height:1.4}
.regle li{margin:8px 0 8px 30px}
.regle b{color:#C9A24A}
.ex{font-family:'DejaVu Serif',serif;font-size:31px;color:#fff}
.quiz{margin-top:22px;border:2px dashed #C9A24A;border-radius:18px;padding:16px 24px;font-size:30px;line-height:1.45}
.quiz b{color:#C9A24A}
.faux{margin-top:20px;background:rgba(0,0,0,.18);border-radius:18px;padding:16px 24px;font-size:30px;line-height:1.5}
.faux .x{color:#ff8a8d;font-weight:800}.faux .v{color:#8DD3A0;font-weight:800}
.pied{position:absolute;left:0;right:0;bottom:0;height:140px;background:rgba(0,0,0,.25);display:flex;align-items:center;padding:0 64px;gap:24px;border-top:3px solid #C9A24A}
.pied img{width:96px;height:96px;border-radius:50%}
.pied .cta{font-size:31px;font-weight:800;line-height:1.25}
.pied .cta span{display:block;font-size:23px;font-weight:500;color:#cfd8cf;margin-top:4px}
"""

def anglais():
    P = [("I", "my", "mon, ma, mes"), ("you", "your", "ton, ta, tes"), ("he", "his", "son, sa (à lui)"), ("she", "her", "son, sa (à elle)"),
         ("it", "its", "son, sa (chose)"), ("we", "our", "notre, nos"), ("they", "their", "leur, leurs"), (None, None, None)]
    g = "".join(f"<div class='c'><div class='s'>{s}</div><div class='p'>{p}</div><div class='fr'>{f}</div></div>" if s else
                "<div class='c' style='display:flex;align-items:center;justify-content:center;font-size:24px;color:#cfd8cf;line-height:1.3'>+ a noun<br>+ un nom</div>" for s, p, f in P)
    corps = f"""<span class="tag">A1 · LESSON 14</span><span class="date">SUMMARY SHEET · DEC 29</span>
<h1>Possessive adjectives: <em>my, your, his, her…</em></h1>
<div class="grille">{g}</div>
<ul class="regle">
<li><b>Same word</b> for one thing or many: <span class="ex">my book, my books</span>.</li>
<li><b>His or her?</b> It depends on the owner, not on the thing: <span class="ex">Paul and his sister. Awa and her brother.</span></li>
<li><b>its</b> = possessive, <b>it's</b> = it is: <span class="ex">The cat is in its bed.</span></li>
</ul>
<div class="faux"><span class="x">✕</span> Awa loves his job. &nbsp;<span class="v">✓</span> Awa loves <b>her</b> job.<br>
<span class="x">✕</span> The dog wants it's ball. &nbsp;<span class="v">✓</span> The dog wants <b>its</b> ball.</div>
<div class="quiz"><b>Your turn:</b> Maria and ___ brother. We love ___ school.<br>Write your answers in the comments!</div>
<div class="pied"><img src="img/jgle-logo.png"><div class="cta">🔔 Follow and subscribe for a new English lesson every day<span>JG's Learning English · Clear English. For everyone.</span></div></div>"""
    return page(EN_CSS, corps)

# ---------------------------------------------------------------- HumanKind Rising (FR)
HK_CSS = """
body{color:#fff;font-family:'DejaVu Serif',serif;background:#000}
.fond{position:absolute;inset:0;background:url(img/hkr-e10-fond.jpg) center/cover}
.voile{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,.62) 45%,rgba(0,0,0,.85) 100%)}
.z{position:relative;padding:70px 70px 0}
.ep{font-family:'Inter';font-weight:700;font-size:24px;letter-spacing:.16em;color:#E8B85A}
h1{font-size:92px;line-height:1.02;margin-top:22px;font-weight:700;text-shadow:0 4px 18px rgba(0,0,0,.6)}
h1 em{font-style:normal;color:#E8B85A}
.idee{font-size:40px;line-height:1.4;margin-top:34px;font-style:italic;color:#f1ece2}
.lab{font-family:'Inter';font-weight:700;font-size:28px;margin-top:40px;color:#e9e4da}
.chemins{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:14px}
.ch{border:1px solid rgba(255,255,255,.22);background:rgba(0,0,0,.35);border-radius:18px;padding:20px 12px;text-align:center}
.ch .fl{font-size:50px;font-family:'Inter'}
.ch .t{font-family:'Inter';font-weight:700;font-size:28px;margin-top:6px}
.ch.up{border-color:#E8B85A}.ch.up .t,.ch.up .fl{color:#E8B85A}
.geste{margin-top:40px;font-family:'Inter';font-size:33px;line-height:1.45;color:#e9e4da}
.geste b{color:#E8B85A}
.q{margin-top:44px;font-size:54px;line-height:1.2;color:#fff}
.pied{position:absolute;left:70px;right:70px;bottom:52px;font-family:'Inter';display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid rgba(255,255,255,.3);padding-top:22px}
.pied .n{font-family:'DejaVu Serif';font-weight:700;font-size:30px}
.pied .cta{font-size:27px;font-weight:700;color:#E8B85A;text-align:right}
"""

def hkr():
    corps = """<div class="fond"></div><div class="voile"></div><div class="z">
<div class="ep">HUMANKIND RISING · ÉPISODE 10</div>
<h1>Tu es une<br><em>possibilité</em></h1>
<div class="idee">Un jasmin restera toujours un jasmin. Toi, personne ne décide à ta place : ni tes gènes, ni ton passé, ni les circonstances.</div>
<div class="lab">Ton humanité, trois chemins :</div><div class="chemins"><div class="ch"><div class="fl">↓</div><div class="t">la perdre</div></div><div class="ch"><div class="fl">→</div><div class="t">la garder</div></div><div class="ch up"><div class="fl">↑</div><div class="t">l'élever</div></div></div>
<div class="geste"><b>Cette semaine :</b> chaque jour, un geste pour quelqu'un que tu ne connais pas. Un sourire, une aide, une attention.</div>
<div class="q">Quel parfum veux-tu laisser dans le monde ?</div>
</div>
<div class="pied"><span class="n">HumanKind Rising</span><span class="cta">🔔 Abonne-toi pour ne manquer<br>aucun épisode</span></div>"""
    return page(HK_CSS, typo(corps))


if __name__ == "__main__":
    sortie = sys.argv[1]
    os.makedirs(sortie, exist_ok=True)
    jobs = []
    def ecrire(nom, html, logo_tiktok=False):
        p = os.path.join(ICI, f"{nom}.html"); open(p, "w").write(html)
        jobs.append({"html": p, "jpg": os.path.join(sortie, f"{nom}.jpg")})
        if logo_tiktok:  # TikTok (DEC-071) : même fiche, sans logo
            p2 = os.path.join(ICI, f"{nom}-tiktok.html"); open(p2, "w").write(html.replace("<body>", "<body class='sans-logo'>"))
            jobs.append({"html": p2, "jpg": os.path.join(sortie, f"{nom}-tiktok.jpg")})
    ecrire("actu-basics-fr", ab("fr"), True)
    ecrire("actu-basics-en", ab("en"), True)
    ecrire("excel-fr", excel(), True)
    ecrire("anglais-en", anglais())
    ecrire("humankind-rising-fr", hkr())
    json.dump(jobs, open(os.path.join(ICI, "jobs.json"), "w"), indent=1)
