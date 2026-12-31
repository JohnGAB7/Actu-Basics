<!-- math -->
# Outils de calcul 1 : fractions, règle de trois, puissances de 10 et notation Σ

Parcours statistique, vidéo 4 · Prérequis : Les quatre opérations sur les nombres entiers et décimaux. Aucune autre connaissance : cette séance ouvre le Parcours mathématiques. Aucune connaissance en programmation : l'exercice de code commence par un mode d'emploi. Actu-Basics Assurance est une entreprise fictive.

## 1. Fractions

Définition. Pour $b \neq 0$, $\frac{a}{b}$ est le nombre qui, multiplié par $b$, donne $a$ ; $a$ est le numérateur, $b$ le dénominateur. Propriété : multiplier ou diviser $a$ et $b$ par un même nombre non nul ne change pas la fraction. Simplifier, c'est diviser par le plus grand diviseur commun ; la fraction est alors irréductible. Opérations : pour additionner, on met au même dénominateur, $\frac{a}{b} + \frac{c}{d} = \frac{a \times d + c \times b}{b \times d}$ ; pour multiplier, on multiplie numérateurs et dénominateurs ; pour diviser par $\frac{c}{d}$ (avec $c \neq 0$), on multiplie par son inverse $\frac{d}{c}$. En clair : une fraction est une division qu'on n'a pas encore faite.

$$\frac{a}{b} + \frac{c}{d} = \frac{a \times d + c \times b}{b \times d}, \qquad \frac{a}{b} \times \frac{c}{d} = \frac{a \times c}{b \times d}, \qquad \frac{a/b}{c/d} = \frac{a}{b} \times \frac{d}{c}$$

$\frac{12}{18} = \frac{2}{3}$ ; $\frac{1}{4} + \frac{1}{6} = \frac{6 + 4}{24} = \frac{10}{24} = \frac{5}{12}$ ; $\frac{2}{3} \times \frac{9}{4} = \frac{18}{12} = \frac{3}{2}$.

## 2. Proportionnalité et règle de trois

Définition. Deux grandeurs $x$ et $y$ sont proportionnelles s'il existe un nombre $k$, le coefficient de proportionnalité, tel que $y = k \times x$ pour toutes les valeurs. Alors $\frac{y}{x} = k$ est constant : c'est la valeur pour une unité. Règle de trois : si $x$ correspond à $y$, alors $x'$ correspond à $y' = y \times \frac{x'}{x}$. Raison : $y' = k \times x'$ avec $k = \frac{y}{x}$. Avant de l'appliquer, il faut vérifier que la situation est proportionnelle : des frais avec une part fixe ($y = 100 + 30 \times x$) ne le sont pas. En clair : on passe par la valeur pour un, puis on multiplie.

$$y' = y \times \frac{x'}{x} = \frac{y}{x} \times x'$$

5 contrats coûtent 240 € : $240/5 = 48$ € par contrat, donc 8 contrats coûtent $48 \times 8 = 384$ €.

## 3. Puissances de 10 et notation scientifique

Définitions. Pour un entier $n \geq 1$, $10^n$ est le produit de $n$ facteurs 10, $10^0 = 1$ et $10^{-n} = \frac{1}{10^n}$. Règles, pour des entiers $a$ et $b$ : $10^a \times 10^b = 10^{a+b}$ (on compte les facteurs 10), $\frac{10^a}{10^b} = 10^{a-b}$, $(10^a)^b = 10^{a \times b}$. La notation scientifique d'un nombre positif est $m \times 10^k$, avec $1 \le m < 10$ et $k$ entier ; l'exposant $k$ donne l'ordre de grandeur. Pour multiplier deux nombres ainsi écrits, on multiplie les $m$ et on additionne les exposants, puis on remet $m$ entre 1 et 10. En clair : l'exposant compte les rangs dont la virgule se déplace.

$$10^a \times 10^b = 10^{a+b}, \qquad \frac{10^a}{10^b} = 10^{a-b}, \qquad (10^a)^b = 10^{a \times b}$$

$45\,000 = 4{,}5 \times 10^4$ ; $0{,}003 = 3 \times 10^{-3}$ ; $(4{,}5 \times 10^4) \times (2 \times 10^{-3}) = 9 \times 10^1 = 90$.

## 4. La notation Σ et sa linéarité

Définition. $\sum_{i=1}^{n} x_i$ se lit « somme des $x_i$ pour $i$ allant de 1 à $n$ » et vaut $x_1 + x_2 + \dots + x_n$ ; $i$ est l'indice, une variable muette (on peut l'appeler $j$ sans rien changer). Propriétés (linéarité), qui se vérifient en écrivant les termes : $\sum (x_i + y_i) = \sum x_i + \sum y_i$ ; $\sum a \times x_i = a \times \sum x_i$ (on met $a$ en facteur) ; $\sum_{i=1}^{n} b = n \times b$ (la constante est ajoutée $n$ fois). Pièges : $\sum x_i^2 \neq (\sum x_i)^2$ et $\sum x_i \times y_i \neq \sum x_i \times \sum y_i$. Usage : la moyenne s'écrit $\bar{x} = \frac{1}{n} \times \sum x_i$. En clair : Σ est une boucle d'additions, et les constantes en sortent.

$$\sum_{i=1}^{n} (a \times x_i + b) = a \times \sum_{i=1}^{n} x_i + n \times b$$

Étape « À la main » : $\sum x_i = 16$, donc $\sum (2x_i - 1) = 2 \times 16 - 4 \times 1 = 28$ ; mais $\sum x_i^2 = 74 \neq 16^2 = 256$.

## 5. La somme des premiers entiers

Propriété. $\sum_{i=1}^{n} i = 1 + 2 + \dots + n = \frac{n(n+1)}{2}$. Démonstration (attribuée à Gauss) : on écrit $S = 1 + 2 + \dots + n$, puis la même somme à l'envers, $S = n + (n - 1) + \dots + 1$. En additionnant terme à terme, chaque colonne vaut $n + 1$, et il y a $n$ colonnes : $2S = n \times (n+1)$, donc $S = \frac{n(n+1)}{2}$. Conséquence avec la linéarité : la somme de termes qui augmentent d'une même quantité (une progression arithmétique) se calcule sans tout additionner. En clair : on apparie le premier et le dernier, le deuxième et l'avant-dernier…

$$\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$$

$n = 100$ : $\frac{100 \times 101}{2} = 5\,050$. Avec la linéarité : $\sum_{i=1}^{10} (3i + 2) = 3 \times 55 + 10 \times 2 = 185$.

## Exemple résolu : Exemple 1 · Une fréquence et sa fraction

Une agence d'Actu-Basics Assurance, une entreprise fictive, compte 18 sinistres pour 240 contrats. Écris la fréquence sous forme irréductible, puis en décimal et en pourcentage.

1. Plus grand diviseur commun de 18 et 240 : 6.
2. $\frac{18}{240} = \frac{3}{40}$.
3. $\frac{3}{40} = 0{,}075$, soit $7{,}5$ %.

**$\frac{3}{40} = 0{,}075 = 7{,}5$ %.** Environ 7 à 8 sinistres pour 100 contrats.

## Erreurs fréquentes

- Additionner numérateurs et dénominateurs : $\frac{1}{4} + \frac{1}{6} \neq \frac{2}{10}$.
- Inverser le rapport ($y \times x / x'$).
- Écrire $\sum b = b$ au lieu de $n \times b$.

## Exercices et réponses

1. *Fondamental.* Simplifie $\frac{45}{60}$, puis calcule $\frac{1}{3} + \frac{1}{4}$ et $\frac{3}{5} \div \frac{9}{10}$. **Réponse :** $\frac{45}{60} = \frac{3}{4}$ (division par 15). $\frac{1}{3} + \frac{1}{4} = \frac{4 + 3}{12} = \frac{7}{12}$. $\frac{3}{5} \times \frac{10}{9} = \frac{30}{45} = \frac{2}{3}$.

2. *Fondamental.* a) 3 kg de fruits coûtent 7,50 € : prix de 5 kg ? b) Un abonnement coûte 20 € plus 2 € par heure. 10 heures coûtent 40 € ; 20 heures coûtent-elles 80 € ? **Réponse :** a) $7{,}50/3 = 2{,}50$ € le kilo ; $2{,}50 \times 5 = 12{,}50$ €. b) Non : $20 + 2 \times 20 = 60$ €. La part fixe de 20 € rend la situation non proportionnelle.

3. *Intermédiaire.* Calcule $\frac{10^3 \times 10^{-7}}{10^{-2}}$, puis écris $0{,}00052$ et $3\,800\,000$ en notation scientifique, et calcule leur produit. **Réponse :** $10^{3 - 7 - (-2)} = 10^{-2}$. $0{,}00052 = 5{,}2 \times 10^{-4}$ ; $3\,800\,000 = 3{,}8 \times 10^6$. Produit : $5{,}2 \times 3{,}8 = 19{,}76$, donc $19{,}76 \times 10^2 = 1{,}976 \times 10^3 = 1\,976$.

4. *Intermédiaire.* Calcule $\sum_{i=1}^{20} i$, puis $\sum_{i=1}^{20} (4i - 3)$ et $\sum_{i=11}^{20} i$. **Réponse :** $\sum_{i=1}^{20} i = \frac{20 \times 21}{2} = 210$. $\sum (4i - 3) = 4 \times 210 - 20 \times 3 = 840 - 60 = 780$. $\sum_{i=11}^{20} i = 210 - \sum_{i=1}^{10} i = 210 - 55 = 155$.

5. *Avancé.* Actu-Basics Assurance, une entreprise fictive, a 50 contrats numérotés de 1 à 50. Le contrat $i$ a une prime de $200 + 4 \times i$ euros. a) Écris la prime totale avec Σ. b) Calcule-la. c) Calcule la prime moyenne. **Réponse :** a) $\sum_{i=1}^{50} (200 + 4 \times i)$. b) Linéarité : $50 \times 200 + 4 \times \sum_{i=1}^{50} i = 10\,000 + 4 \times 1\,275 = 10\,000 + 5\,100 = 15\,100$ €. c) $\frac{15\,100}{50} = 302$ €.

## À retenir

- Fractions : somme au même dénominateur, produit terme à terme, quotient par l'inverse.
- Règle de trois : $y' = \frac{y}{x} \times x'$, seulement si c'est proportionnel.
- $10^a \times 10^b = 10^{a+b}$ ; notation scientifique $m \times 10^k$, $1 \le m < 10$.
- $\sum (a \times x_i + b) = a \times \sum x_i + n \times b$ ; $\sum x_i^2 \neq (\sum x_i)^2$.
- $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$.
