<!-- math -->
# Vecteurs, matrices et produit matriciel

Parcours mathématiques, vidéo 11 · Prérequis : Notation Σ (module S04). Résoudre une équation du premier degré, comme $3 \times x + 2 = 11$. Aucune connaissance en programmation : l'exercice de code commence par un mode d'emploi. Actu-Basics Assurance est une entreprise fictive.

## 1. Matrices et vecteurs

Définitions. Une matrice $n \times m$ est un tableau de nombres à $n$ lignes et $m$ colonnes ; $a_{ij}$ est le coefficient de la ligne $i$ et de la colonne $j$. Une matrice à une seule colonne est un vecteur colonne, à une seule ligne un vecteur ligne. Une matrice carrée a autant de lignes que de colonnes ; la matrice identité $I$ a des 1 sur la diagonale et des 0 ailleurs. Opérations terme à terme : la somme $A + B$ de deux matrices de même taille additionne les coefficients de même place, et $k \times A$ multiplie chaque coefficient par le nombre $k$. Exemple : pour $A = \begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix}$, $a_{21} = 2$ et $2 \times A = \begin{pmatrix} 6 & 2 \\ 4 & 8 \end{pmatrix}$. En clair : une matrice est un tableau Excel, et ses opérations simples se font case par case.

$$A = \begin{pmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{pmatrix} \qquad I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$$

Le premier indice donne la ligne, le second la colonne.

## 2. Le produit de matrices

Définition. Si $A$ est $n \times m$ et $B$ est $m \times p$, le produit $A \times B$ est la matrice $n \times p$ de coefficients $(A \times B)_{ij} = \sum_{k=1}^{m} a_{ik} \times b_{kj}$ : la ligne $i$ de $A$ et la colonne $j$ de $B$ sont multipliées terme à terme, puis additionnées. Il n'existe que si le nombre de colonnes de $A$ égale le nombre de lignes de $B$. Pourquoi cette définition ? Parce qu'elle écrit un système linéaire : $\begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix} \times \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 3 \times x + 1 \times y \\ 2 \times x + 4 \times y \end{pmatrix}$, et enchaîner deux transformations linéaires revient à multiplier leurs matrices. Propriétés : $A \times I = I \times A = A$ ; en général $A \times B \neq B \times A$ (l'ordre compte). Exemple : $A \times A = \begin{pmatrix} 3 \times 3 + 1 \times 2 & 3 \times 1 + 1 \times 4 \\ 2 \times 3 + 4 \times 2 & 2 \times 1 + 4 \times 4 \end{pmatrix} = \begin{pmatrix} 11 & 7 \\ 14 & 18 \end{pmatrix}$.

$$(A \times B)_{ij} = \sum_{k=1}^{m} a_{ik} \times b_{kj}$$

Taille : $(n \times m)$ fois $(m \times p)$ donne $n \times p$ ; les deux $m$ du milieu doivent être égaux.

## 3. Le déterminant 2 × 2

Définition. Pour $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $\det A = a \times d - b \times c$. Interprétation : $|\det A|$ est l'aire du parallélogramme formé par les deux colonnes de $A$, c'est-à-dire le facteur par lequel $A$ multiplie les aires. Propriété : $\det A = 0$ exactement quand les deux lignes (ou les deux colonnes) sont proportionnelles ; le parallélogramme est alors aplati, et $A$ écrase le plan sur une droite. Exemples : $\det \begin{pmatrix} 2 & 5 \\ 1 & 3 \end{pmatrix} = 6 - 5 = 1$ ; $\det \begin{pmatrix} 2 & 4 \\ 1 & 2 \end{pmatrix} = 4 - 4 = 0$, et en effet la première ligne est le double de la seconde. En clair : le déterminant dit si la matrice garde de la « place » ou si elle écrase tout.

$$\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = a \times d - b \times c$$

Diagonale principale moins diagonale secondaire, dans cet ordre.

## 4. L'inverse d'une matrice 2 × 2

Définition. L'inverse de $A$, si elle existe, est la matrice $A^{-1}$ telle que $A \times A^{-1} = A^{-1} \times A = I$. Propriété : si $\det A \neq 0$, $A^{-1} = \frac{1}{a \times d - b \times c} \times \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$. Démonstration par le produit : $\begin{pmatrix} a & b \\ c & d \end{pmatrix} \times \begin{pmatrix} d & -b \\ -c & a \end{pmatrix} = \begin{pmatrix} a \times d - b \times c & -a \times b + b \times a \\ c \times d - d \times c & -c \times b + d \times a \end{pmatrix} = (a \times d - b \times c) \times I$ ; en divisant par $\det A$, on obtient $I$. Si $\det A = 0$, aucune inverse n'existe : le produit ci-dessus vaut la matrice nulle, et on ne peut pas diviser. Exemple : $\begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix}^{-1} = \frac{1}{10} \times \begin{pmatrix} 4 & -1 \\ -2 & 3 \end{pmatrix}$. En clair : on échange les deux coefficients de la diagonale, on change le signe des deux autres, et on divise par le déterminant.

$$A^{-1} = \frac{1}{a \times d - b \times c} \times \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$

Contrôle obligatoire : $A \times A^{-1}$ doit redonner $I$.

## 5. Systèmes 2 × 2 et règle de Cramer

Le système $a \times x + b \times y = e$, $c \times x + d \times y = f$ s'écrit $A \times v = w$ avec $v = \begin{pmatrix} x \\ y \end{pmatrix}$ et $w = \begin{pmatrix} e \\ f \end{pmatrix}$ (section 2). Si $\det A \neq 0$, on multiplie à gauche par $A^{-1}$ : $A^{-1} \times A \times v = I \times v = v$, donc la solution unique est $v = A^{-1} \times w$. En effectuant ce produit avec la formule de la section 4 : $x = \frac{d \times e - b \times f}{a \times d - b \times c}$ et $y = \frac{a \times f - c \times e}{a \times d - b \times c}$, c'est la règle de Cramer. Si $\det A = 0$, les deux équations ont des membres de gauche proportionnels : soit elles se contredisent (aucune solution), soit elles disent la même chose (une infinité). Exemple : $3 \times x + y = 7$ et $2 \times x + 4 \times y = 18$ donnent $x = \frac{28 - 18}{10} = 1$ et $y = \frac{54 - 14}{10} = 4$.

$$x = \frac{d \times e - b \times f}{a \times d - b \times c} \qquad y = \frac{a \times f - c \times e}{a \times d - b \times c}$$

On remplace la colonne de l'inconnue par le second membre, et on divise par $\det A$.

## Exemple résolu : Exemple 1 · L'ordre compte

Pour $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ et $B = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$, calcule $A \times B$ et $B \times A$.

1. $A \times B = \begin{pmatrix} 1 \times 2 + 2 \times 1 & 1 \times 0 + 2 \times 3 \\ 0 \times 2 + 1 \times 1 & 0 \times 0 + 1 \times 3 \end{pmatrix} = \begin{pmatrix} 4 & 6 \\ 1 & 3 \end{pmatrix}$.
2. $B \times A = \begin{pmatrix} 2 \times 1 + 0 \times 0 & 2 \times 2 + 0 \times 1 \\ 1 \times 1 + 3 \times 0 & 1 \times 2 + 3 \times 1 \end{pmatrix} = \begin{pmatrix} 2 & 4 \\ 1 & 5 \end{pmatrix}$.
3. Les deux produits sont différents.

**$A \times B \neq B \times A$.** Faire $B$ puis $A$ n'est pas faire $A$ puis $B$, comme pour deux remises successives de nature différente.

## Erreurs fréquentes

- Multiplier case par case au lieu de ligne par colonne ; supposer $A \times B = B \times A$.
- Oublier un changement de signe ou la division par le déterminant.
- Mélanger l'ordre des inconnues entre les deux lignes.

## Exercices et réponses

1. *Fondamental.* Calcule $\begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{pmatrix} \times \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}$. Peut-on faire le produit dans l'autre ordre ? **Réponse :** Tailles : $(2 \times 3)$ fois $(3 \times 1)$ donne $2 \times 1$. $\begin{pmatrix} 1 + 0 + 6 \\ 4 + 0 + 12 \end{pmatrix} = \begin{pmatrix} 7 \\ 16 \end{pmatrix}$. Dans l'autre ordre, $(3 \times 1)$ fois $(2 \times 3)$ : 1 colonne contre 2 lignes, le produit n'existe pas.

2. *Fondamental.* Calcule les déterminants de $\begin{pmatrix} 4 & 2 \\ 6 & 3 \end{pmatrix}$, $\begin{pmatrix} 5 & -2 \\ 3 & 1 \end{pmatrix}$ et $\begin{pmatrix} 0{,}5 & 0 \\ 0 & 4 \end{pmatrix}$. **Réponse :** $4 \times 3 - 2 \times 6 = 12 - 12 = 0$ : la seconde ligne vaut 1,5 fois la première. $5 \times 1 - (-2) \times 3 = 5 + 6 = 11$. $0{,}5 \times 4 - 0 \times 0 = 2$.

3. *Intermédiaire.* Calcule l'inverse de $\begin{pmatrix} 4 & 7 \\ 2 & 6 \end{pmatrix}$ et vérifie la première case du produit. **Réponse :** $\det = 24 - 14 = 10$. $A^{-1} = \frac{1}{10} \times \begin{pmatrix} 6 & -7 \\ -2 & 4 \end{pmatrix} = \begin{pmatrix} 0{,}6 & -0{,}7 \\ -0{,}2 & 0{,}4 \end{pmatrix}$. Première case de $A \times A^{-1}$ : $4 \times 0{,}6 + 7 \times (-0{,}2) = 2{,}4 - 1{,}4 = 1$.

4. *Intermédiaire.* Résous $x + 2 \times y = 8$ et $3 \times x - y = 3$. **Réponse :** $A = \begin{pmatrix} 1 & 2 \\ 3 & -1 \end{pmatrix}$, $\det A = -1 - 6 = -7$. $x = \frac{(-1) \times 8 - 2 \times 3}{-7} = \frac{-14}{-7} = 2$ ; $y = \frac{1 \times 3 - 3 \times 8}{-7} = \frac{-21}{-7} = 3$. Contrôle : $2 + 6 = 8$ et $6 - 3 = 3$.

5. *Avancé.* Chez Actu-Basics Assurance, une entreprise fictive, chaque année un assuré de la classe « bonus » y reste avec la proportion 0,9 et passe en « malus » avec 0,1 ; un assuré « malus » passe en « bonus » avec 0,3 et reste « malus » avec 0,7. Matrice $P = \begin{pmatrix} 0{,}9 & 0{,}1 \\ 0{,}3 & 0{,}7 \end{pmatrix}$ (ligne : classe de départ). Le portefeuille compte 800 « bonus » et 200 « malus ». a) Répartition après 1 an. b) Après 2 ans, par $P \times P$. c) Répartition stable $(u, v)$ avec $u + v = 1\,000$. **Réponse :** a) $(800, 200) \times P = (800 \times 0{,}9 + 200 \times 0{,}3, \; 800 \times 0{,}1 + 200 \times 0{,}7) = (780, 220)$. b) $P \times P = \begin{pmatrix} 0{,}84 & 0{,}16 \\ 0{,}48 & 0{,}52 \end{pmatrix}$, et $(800, 200) \times P \times P = (672 + 96, \; 128 + 104) = (768, 232)$. c) Stable : $0{,}1 \times u = 0{,}3 \times v$ (autant de sorties que d'entrées en « bonus ») et $u + v = 1\,000$. Système : $-0{,}1 \times u + 0{,}3 \times v = 0$, $u + v = 1\,000$ ; $\det = -0{,}1 - 0{,}3 = -0{,}4$ ; $u = \frac{0 - 0{,}3 \times 1\,000}{-0{,}4} = 750$ et $v = \frac{-0{,}1 \times 1\,000 - 0}{-0{,}4} = 250$.

## À retenir

- Matrice $n \times m$ : $n$ lignes, $m$ colonnes ; $a_{ij}$ ligne $i$, colonne $j$.
- $(A \times B)_{ij} = \sum_k a_{ik} \times b_{kj}$ ; $(n \times m)$ fois $(m \times p)$ donne $n \times p$ ; $A \times B \neq B \times A$.
- $\det = a \times d - b \times c$ ; nul si les lignes sont proportionnelles.
- $A^{-1} = \frac{1}{\det A} \times \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$, si $\det A \neq 0$.
- Cramer : $x = \frac{d \times e - b \times f}{\det A}$, $y = \frac{a \times f - c \times e}{\det A}$.
