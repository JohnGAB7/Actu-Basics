"""Recalcule chaque nombre de la vidéo 3 « Observer ou expérimenter, mesurer juste et repérer les erreurs de données ».
Lancer : python verifier_calculs.py  (aucune dépendance). Échoue au premier écart."""

def ok(libelle, obtenu, attendu, tol=1e-9):
    assert abs(obtenu - attendu) <= tol, f"{libelle} : {obtenu} au lieu de {attendu}"
    print(f"OK  {libelle} = {obtenu:.6g}")

# Ouverture et chapitre 1 : appli de conduite, étude observationnelle (100 chauffeurs, un an chacun)
ok("fréquence avec appli 9/50", 9 / 50, 0.18)
ok("fréquence sans appli 21/50", 21 / 50, 0.42)
ok("écart observé 0,42 - 0,18", 21 / 50 - 9 / 50, 0.24)
# Facteur de confusion : la nuit
ok("part de nuit avec appli 10/50", 10 / 50, 0.2)
ok("part de nuit sans appli 40/50", 40 / 50, 0.8)
ok("nuit, avec appli 5/10", 5 / 10, 0.5)
ok("nuit, sans appli 20/40", 20 / 40, 0.5)
ok("jour, avec appli 4/40", 4 / 40, 0.1)
ok("jour, sans appli 1/10", 1 / 10, 0.1)
ok("total avec appli 5+4", 5 + 4, 9)
ok("total sans appli 20+1", 20 + 1, 21)
# Exemple 1.3 : tableau des caractéristiques initiales (essai de 8 chauffeurs, 4 et 4 ; 4 conduisent la nuit)
age_a = [28, 35, 41, 46]; age_t = [33, 29, 52, 38]   # Awa, Moussa, Fatou, Kwame | Aïcha, Yao, Ibrahim, Mariam
ok("somme âges appli", sum(age_a), 150)
ok("âge moyen groupe appli", sum(age_a) / 4, 37.5)
ok("somme âges témoin", sum(age_t), 152)
ok("âge moyen groupe témoin", sum(age_t) / 4, 38)
ok("conducteurs de nuit, tirage 1 : 2 et 2", 2 + 2, 4)
ok("conducteurs de nuit, tirage 2 : 1 et 3", 1 + 3, 4)
# Exercice 1.3 (type examen) : essai de 60 chauffeurs, 30 et 30
ok("ex 1.3 appli 6/30", 6 / 30, 0.2)
ok("ex 1.3 témoin 9/30", 9 / 30, 0.3)
ok("ex 1.3 écart", 9 / 30 - 6 / 30, 0.1, 1e-12)
# Fin : essai randomisé de 100 chauffeurs, 50 et 50
ok("essai, fréquence appli 15/50", 15 / 50, 0.3)
ok("essai, fréquence témoin 18/50", 18 / 50, 0.36)
ok("essai, écart 0,36 - 0,30", 18 / 50 - 15 / 50, 0.06, 1e-12)
ok("part de nuit essai appli 26/50", 26 / 50, 0.52)
ok("part de nuit essai témoin 24/50", 24 / 50, 0.48)
# Exercice 1.2 : petit essai 4 et 4
ok("ex 1.2 appli 1/4", 1 / 4, 0.25)
ok("ex 1.2 témoin 3/4", 3 / 4, 0.75)

# Chapitre 2 : non-réponse (1 000 questionnaires de satisfaction, notes de 1 à 5)
ok("taux de réponse 400/1000", 400 / 1000, 0.4)
ok("rapides : taux 300/500", 300 / 500, 0.6)
ok("lents : taux 100/500", 100 / 500, 0.2)
ok("somme des notes des répondants 300×4,6 + 100×3", 300 * 4.6 + 100 * 3, 1680, 1e-9)
ok("moyenne des répondants 1680/400", (300 * 4.6 + 100 * 3) / 400, 4.2, 1e-12)
ok("moyenne si chaque groupe ressemble à ses répondants (500×4,6+500×3)/1000", (500 * 4.6 + 500 * 3) / 1000, 3.8, 1e-12)
ok("somme 500×4,6", 500 * 4.6, 2300, 1e-9)
ok("somme 500×3", 500 * 3, 1500)
# Rupture de série : vols de téléphone déclarés
ok("rapport 310/130", 310 / 130, 2.3846, 1e-4)
ok("rapport 320/310 (même méthode)", 320 / 310, 1.0323, 1e-4)
ok("rapport 130/125 (même méthode)", 130 / 125, 1.04)
# Exemple 2.4 : erreurs de données (montants en francs)
brut = [250000, 180, 95000, 250000]
ok("moyenne brute", sum(brut) / 4, 148795)
ok("somme brute", sum(brut), 595180)
propre = [250000, 180000, 95000]
ok("somme nettoyée", sum(propre), 525000)
ok("moyenne nettoyée", sum(propre) / 3, 175000)
# Exercice 2.1
ok("ex 2.1 taux 150/600", 150 / 600, 0.25)
# Exercice 2.3 (type examen) : 800 questionnaires, 2 agences
ok("ex 2.3 agence Nord taux 240/400", 240 / 400, 0.6)
ok("ex 2.3 agence Sud taux 80/400", 80 / 400, 0.2)
ok("ex 2.3 moyenne répondants (240×4 + 80×2)/320", (240 * 4 + 80 * 2) / 320, 3.5)
ok("ex 2.3 somme 240×4 + 80×2", 240 * 4 + 80 * 2, 1120)
ok("ex 2.3 moyenne par agence (400×4 + 400×2)/800", (400 * 4 + 400 * 2) / 800, 3)

# Chapitre 3 : mesurer juste. Pèse-personne déréglé de +2 kg, vraie masse 60 kg
m = [62.3, 61.8, 62.1, 61.9, 61.9]
ok("somme des 5 mesures", sum(m), 310, 1e-9)
ok("moyenne des 5 mesures", sum(m) / 5, 62, 1e-9)
bruit = [x - 62 for x in m]
ok("somme des bruits", sum(bruit), 0, 1e-9)
ok("biais 62 - 60", 62 - 60, 2)
ok("erreur de la 1re mesure 62,3 - 60", 62.3 - 60, 2.3, 1e-9)
ok("bruit de la 1re mesure 62,3 - 62", 62.3 - 62, 0.3, 1e-9)
# Exemple 3.3 : vitesses mesurées par le GPS de l'appli (biais -3 km/h) : 4 trajets
v_vraie = [40, 44, 36, 40]
v_mes = [36.5, 41.5, 32.5, 37.5]
ok("moyenne vraie", sum(v_vraie) / 4, 40)
ok("moyenne mesurée", sum(v_mes) / 4, 37)
ok("somme mesurée", sum(v_mes), 148)
ok("biais moyen 37 - 40", sum(v_mes) / 4 - sum(v_vraie) / 4, -3)
ok("bruits (mesure - vraie + 3) somme", sum(a - b + 3 for a, b in zip(v_mes, v_vraie)), 0, 1e-9)
# Exercice 3.1 : balance +1,5 kg, vraie masse 50 kg
e = [51.4, 51.7, 51.5, 51.4]
ok("ex 3.1 somme", sum(e), 206, 1e-9)
ok("ex 3.1 moyenne", sum(e) / 4, 51.5, 1e-9)
ok("ex 3.1 biais", sum(e) / 4 - 50, 1.5, 1e-9)
print("Tous les calculs sont justes.")
