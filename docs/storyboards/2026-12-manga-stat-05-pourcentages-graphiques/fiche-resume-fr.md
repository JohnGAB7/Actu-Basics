<!-- math -->
# Pourcentages, graphiques et premières probabilités : lire un chiffre sans erreur

Parcours statistique, vidéo 5 · Prérequis : Séances S01 à S03 : taux, fréquence, parts. Multiplier et diviser des nombres décimaux ; racine carrée (niveau fin de lycée). Aucune connaissance en programmation : l'exercice de code commence par un mode d'emploi. Actu-Basics Assurance est une entreprise fictive.

## 1. Évolution relative et coefficient multiplicateur

Définitions. Quand une grandeur passe de $V_0$ (valeur de départ) à $V_1$ (valeur d'arrivée), son évolution absolue est $V_1 - V_0$ et son évolution relative est $t = \frac{V_1 - V_0}{V_0}$, souvent exprimée en pourcentage. Le coefficient multiplicateur est $1 + t = \frac{V_1}{V_0}$ : c'est le nombre par lequel on multiplie $V_0$ pour obtenir $V_1$. Une hausse de 20 % correspond au coefficient $1{,}2$ ; une baisse de 10 %, au coefficient $0{,}9$. En clair : on divise toujours par la valeur de départ ; le coefficient est plus pratique que le pourcentage dès qu'il y a plusieurs étapes.

$$t = \frac{V_1 - V_0}{V_0}, \qquad V_1 = V_0 \times (1 + t)$$

Une prime de 500 € qui passe à 600 € : $t = \frac{100}{500} = 0{,}2$, soit +20 %, et $600 = 500 \times 1{,}2$.

## 2. Évolutions enchaînées, réciproque et taux moyen

Propriété. Après plusieurs évolutions successives $t_1, t_2, \dots, t_k$, la valeur finale vaut $V_0 \times (1 + t_1) \times (1 + t_2) \times \dots \times (1 + t_k)$ : les coefficients se multiplient, les pourcentages ne s'additionnent pas. Raison : la deuxième évolution s'applique à la valeur déjà modifiée, pas à $V_0$. L'évolution réciproque, qui ramène à la valeur de départ, a pour coefficient $\frac{1}{1 + t}$ : après −20 % (coefficient $0{,}8$), il faut $\frac{1}{0{,}8} = 1{,}25$, soit +25 %. Le taux moyen sur $n$ périodes est le taux constant $t_m$ qui donne la même évolution globale : $(1 + t_m)^n = 1 + t_{\text{globale}}$, donc $1 + t_m = (1 + t_{\text{globale}})^{1/n}$, la racine $n$-ième, c'est-à-dire le nombre qui, multiplié $n$ fois par lui-même, redonne $1 + t_{\text{globale}}$. Pour $n = 2$, c'est la racine carrée. En clair : multiplier les coefficients, jamais additionner les pourcentages.

$$1 + t_{\text{globale}} = (1 + t_1) \times (1 + t_2) \times \dots \times (1 + t_k)$$

+20 % puis −10 % : $1{,}2 \times 0{,}9 = 1{,}08$, soit +8 %, et non +10 %. +10 % puis −10 % : $1{,}1 \times 0{,}9 = 0{,}99$, soit −1 %.

$$1 + t_m = \sqrt{1 + t_{\text{globale}}} \quad (n = 2)$$

+21 % en deux ans : $\sqrt{1{,}21} = 1{,}1$, soit 10 % par an, et non $21/2 = 10{,}5$ %.

## 3. Points de pourcentage ou pourcentage

Définition. Quand la grandeur étudiée est elle-même un taux (taux de sinistres, taux de chômage, taux d'intérêt), la différence de deux taux s'exprime en points de pourcentage. Un taux qui passe de 4 % à 5 % gagne 1 point ; son évolution relative est $\frac{5 - 4}{4} = 25$ %. Les deux phrases « +1 point » et « +25 % » sont justes ; la phrase « +1 % » est fausse. En clair : les points mesurent l'écart, le pourcentage mesure l'écart rapporté au départ.

## 4. Taux pour 1 000

Définition. Pour comparer des groupes de tailles différentes, on rapporte le nombre d'événements à l'effectif exposé : $\text{taux} = 1\,000 \times \frac{\text{événements}}{\text{effectif}}$, lu « pour 1 000 » et noté ‰. On choisit 1 000 (ou 100 000) pour éviter des nombres trop petits. En clair : un groupe qui a plus d'événements n'est pas forcément plus risqué ; il est peut-être seulement plus grand. Dans la séance S01, la fréquence de sinistres rapportait déjà les sinistres à une exposition : le taux pour 1 000 est la même idée.

$$\text{taux pour 1 000} = 1\,000 \times \frac{\text{événements}}{\text{effectif}}$$

30 vols sur 10 000 motos : $1\,000 \times 30 / 10\,000 = 3$ ‰. 9 vols sur 1 500 motos : $6$ ‰. Le petit groupe a moins de vols mais un risque deux fois plus élevé.

## 5. Graphiques trompeurs

Définitions. Un axe des ordonnées tronqué ne part pas de 0. Sur un diagramme en barres, il grossit les écarts : avec un axe qui part de $a$, deux barres de hauteurs $b$ et $c$ paraissent dans le rapport $\frac{c - a}{b - a}$ au lieu de $\frac{c}{b}$. Une image ou une icône agrandie d'un facteur $k$ en hauteur et en largeur voit sa surface multipliée par $k^2$ : l'œil perçoit la surface, pas la hauteur. En clair : sur un diagramme en barres, l'axe doit partir de 0 ; une courbe peut avoir un axe tronqué si on l'indique clairement, car on y lit des variations, pas des rapports de hauteur.

$$\text{rapport perçu} = \frac{c - a}{b - a}, \qquad \text{rapport vrai} = \frac{c}{b}$$

Barres de 96 et 98 sur un axe qui part de 95 : $\frac{3}{1} = 3$ perçu, pour $\frac{98}{96} \approx 1{,}02$ vrai.

## Exemple résolu : Exemple 1 · Un taux de sinistres qui passe de 4 % à 5 %

Le taux de sinistres d'un portefeuille d'Actu-Basics Assurance, une entreprise fictive, passe de 4 % à 5 %. Décris ce changement en points et en pourcentage, et corrige la phrase « le taux a augmenté de 1 % ».

1. Écart : $5 - 4 = 1$ point de pourcentage.
2. Évolution relative : $\frac{5 - 4}{4} = \frac{1}{4} = 0{,}25$, soit +25 %.
3. « +1 % » voudrait dire passer de 4 % à $4 \times 1{,}01 = 4{,}04$ %.

**+1 point, soit +25 %.** Le risque a augmenté d'un quart : dire « +1 % » le minimise vingt-cinq fois.

## Erreurs fréquentes

- Diviser par la valeur d'arrivée.
- Dire « +1 % » pour +1 point.
- Additionner les pourcentages.
- Diviser le taux global par le nombre de périodes pour obtenir le taux moyen.
- Comparer 30 vols à 9 vols sans regarder les effectifs.
- Juger un écart à l'œil sur un axe tronqué.

## Exercices et réponses

1. *Fondamental.* Le taux de chômage d'une région passe de 8 % à 6 %. Donne l'évolution en points et en pourcentage, et dis laquelle des phrases est juste : a) « le chômage a baissé de 2 % » ; b) « le chômage a baissé de 2 points » ; c) « le chômage a baissé de 25 % ». **Réponse :** Écart : $6 - 8 = -2$ points. Évolution relative : $\frac{6 - 8}{8} = -0{,}25$, soit −25 %. a) Fausse. b) Juste. c) Juste.

2. *Fondamental.* Calcule l'évolution globale : a) +10 % puis +10 % ; b) −20 % puis +20 % ; c) +5 % trois années de suite. **Réponse :** a) $1{,}1 \times 1{,}1 = 1{,}21$ : +21 %. b) $0{,}8 \times 1{,}2 = 0{,}96$ : −4 %. c) $1{,}05 \times 1{,}05 \times 1{,}05 = 1{,}157625$ : environ +15,8 %.

3. *Intermédiaire.* Une prime de 400 € baisse de 20 % lors d'une promotion. a) Quelle est la prime en promotion ? b) De quel pourcentage faut-il l'augmenter pour revenir à 400 € ? c) Vérifie. **Réponse :** a) $400 \times 0{,}8 = 320$ €. b) Coefficient réciproque : $\frac{1}{0{,}8} = 1{,}25$, soit +25 %. c) $320 \times 1{,}25 = 400$ €.

4. *Intermédiaire.* L'agence A a 45 sinistres pour 9 000 contrats, l'agence B 18 sinistres pour 2 400 contrats. Laquelle a le plus de sinistres ? Laquelle a le taux le plus élevé ? Donne l'écart des taux en points pour 1 000 et en pourcentage. **Réponse :** A a plus de sinistres : 45 contre 18. Taux de A : $1\,000 \times 45/9\,000 = 5$ ‰. Taux de B : $1\,000 \times 18/2\,400 = 7{,}5$ ‰. Écart : $7{,}5 - 5 = 2{,}5$ points pour 1 000, soit $\frac{2{,}5}{5} = 50$ % de plus pour B.

5. *Avancé.* Le coût moyen d'un sinistre passe de 2 000 € à 2 420 € en deux ans. a) Quelle est l'évolution globale ? b) Quel est le taux annuel moyen ? c) Un analyste annonce « 10,5 % par an » : d'où vient son erreur ? d) Sur un diagramme en barres dont l'axe commence à 1 900 €, combien de fois la barre de 2 420 € paraît-elle plus haute que celle de 2 000 € ? **Réponse :** a) $\frac{2\,420}{2\,000} = 1{,}21$ : +21 %. b) $1 + t_m = \sqrt{1{,}21} = 1{,}1$ : 10 % par an. Vérification : $2\,000 \times 1{,}1 = 2\,200$, puis $2\,200 \times 1{,}1 = 2\,420$. c) Il a divisé 21 % par 2, comme si les hausses s'additionnaient. Avec 10,5 % par an : $2\,000 \times 1{,}105^2 \approx 2\,442$ €, trop haut. d) Parties visibles : $2\,420 - 1\,900 = 520$ et $2\,000 - 1\,900 = 100$, rapport perçu $5{,}2$ pour un vrai rapport de $1{,}21$.

## À retenir

- Évolution relative : $t = (V_1 - V_0)/V_0$ ; coefficient $1 + t$.
- Évolutions successives : multiplier les coefficients, jamais additionner les pourcentages.
- Réciproque : $1/(1 + t)$ ; taux moyen sur $n$ périodes : racine $n$-ième du coefficient global.
- Écart de deux taux : en points ; évolution d'un taux : en pourcentage.
- Comparer des groupes : taux pour 1 000 ; diagramme en barres : axe à 0.
