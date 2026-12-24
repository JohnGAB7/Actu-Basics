# Parcours probabilités : démonstrations à écrire au tableau (reprise des vidéos 18, 19, 15, 12, 13, 11, puis 8 et 10)

Consigne de JG du 24/12/2026 : quand une démonstration sert la compréhension, elle s'écrit à la main, étape par
étape, au lieu d'être seulement dite pendant que l'écran reste figé. Le vectoriel garde sa place (courbes, aires,
arbres) ; l'écriture à la main prend la sienne (enchaînement logique d'une preuve). Ce fichier prépare le texte de
chaque démonstration, une ligne de tableau par étape, avec la phrase de voix qui l'accompagne. Il sera versé dans les
fiches dès que la page « démonstration au tableau » existera dans le moteur (plusieurs lignes à la craie, écrites
l'une après l'autre, chacune calée sur sa phrase de voix, croquis à la main facultatif).

Convention : chaque étape = `tex` (identique en FR et EN sauf mention) + voix FR + voix EN, une phrase de voix par
ligne (majuscule, au moins quatre mots, DEC-044). Les formules restent celles des fiches actuelles.

## Vidéo 18 · Loi de la variance totale (page 9 de la fiche)

Énoncé (déjà au tableau) : `V(X)=E\left(V(X\mid Y)\right)+V\left(E(X\mid Y)\right)`

| # | Ligne au tableau | Voix FR | Voix EN |
|---|---|---|---|
| 1 | `V(X\mid Y)=E(X^2\mid Y)-E(X\mid Y)^2` | On part de la définition de la variance conditionnelle. | We start from the definition of conditional variance. |
| 2 | `E(X^2\mid Y)=V(X\mid Y)+E(X\mid Y)^2` | On l'inverse pour isoler le moment d'ordre deux conditionnel. | We rearrange it to isolate the conditional second moment. |
| 3 | `E(X^2)=E\left(E(X^2\mid Y)\right)=E\left(V(X\mid Y)\right)+E\left(E(X\mid Y)^2\right)` | Par la loi de l'espérance totale, on prend l'espérance des deux côtés. | By the law of total expectation, we take the mean of both sides. |
| 4 | `E(X)^2=E\left(E(X\mid Y)\right)^2` | De même, l'espérance de X est l'espérance de E de X sachant Y. | Likewise, the mean of X is the mean of E of X given Y. |
| 5 | `V(X)=E(X^2)-E(X)^2=E\left(V(X\mid Y)\right)+\underbrace{E\left(E(X\mid Y)^2\right)-E\left(E(X\mid Y)\right)^2}_{V(E(X\mid Y))}` | On soustrait : les deux derniers termes forment la variance de E de X sachant Y. | We subtract: the last two terms form the variance of E of X given Y. |

Croquis à la main conseillé : deux groupes de points, l'étalement dans chaque groupe (flèches courtes) et l'écart
entre les centres des groupes (flèche longue).

## Vidéo 19 · Espérance par la fonction de survie (page 6 de la fiche)

Énoncé : `E(X)=\int_0^{\infty}S(x)\,dx\qquad E\left((X-d)_+\right)=\int_d^{\infty}S(x)\,dx`

| # | Ligne au tableau | Voix FR | Voix EN |
|---|---|---|---|
| 1 | `X=\int_0^{X}1\,dx=\int_0^{\infty}\mathbf{1}_{\{x<X\}}\,dx` | Une perte X est la longueur du segment de zéro à X. | A loss X is the length of the segment from zero to X. |
| 2 | `E\left(\mathbf{1}_{\{x<X\}}\right)=P(X>x)=S(x)` | La tranche placée en x ne compte que si la perte dépasse x, avec la probabilité S de x. | The slice at x only counts if the loss exceeds x, with probability S of x. |
| 3 | `E(X)=\int_0^{\infty}E\left(\mathbf{1}_{\{x<X\}}\right)dx=\int_0^{\infty}S(x)\,dx` | On fait la moyenne tranche par tranche, puis on additionne toutes les tranches. | We average slice by slice, then add up all the slices. |
| 4 | `(X-d)_+=\int_d^{\infty}\mathbf{1}_{\{x<X\}}\,dx\ \Rightarrow\ E\left((X-d)_+\right)=\int_d^{\infty}S(x)\,dx` | Avec la franchise, seules les tranches au-delà de d sont payées. | With the deductible, only the slices beyond d are paid. |

Croquis à la main conseillé : un segment de 0 à X découpé en tranches dx, les tranches avant d grisées. Puis
l'animation vectorielle `paiement` (déjà dans la fiche) montre l'aire.

Note : l'indicatrice est nouvelle dans le parcours ; la définir en une phrase (« vaut 1 si x < X, 0 sinon »).

## Vidéo 15 · Moments par les dérivées en 0 (page 10) et somme indépendante (page 17)

Page 10, énoncé : `M^{(k)}(0)=E\left(X^k\right)`

| # | Ligne au tableau | Voix FR | Voix EN |
|---|---|---|---|
| 1 | `M(t)=E\left(e^{tX}\right)=\sum_x e^{tx}\,p(x)` | Dans le cas discret, M de t est une somme pondérée d'exponentielles. | In the discrete case, M of t is a weighted sum of exponentials. |
| 2 | `M'(t)=\sum_x x\,e^{tx}\,p(x)` | On dérive chaque terme, et chacun prend un facteur x. | We differentiate each term, and each one gains a factor x. |
| 3 | `M'(0)=\sum_x x\,p(x)=E(X)` | En t égale zéro, l'exponentielle vaut un : il reste l'espérance. | At t equals zero, the exponential is one: the mean remains. |
| 4 | `M''(0)=\sum_x x^2\,p(x)=E(X^2)\qquad V(X)=M''(0)-M'(0)^2` | Une seconde dérivée ajoute un second facteur x, d'où la variance. | A second derivative adds a second factor x, hence the variance. |

Page 17, énoncé : `M_{X+Y}(t)=M_X(t)\,M_Y(t)`

| # | Ligne au tableau | Voix FR | Voix EN |
|---|---|---|---|
| 1 | `M_{X+Y}(t)=E\left(e^{t(X+Y)}\right)=E\left(e^{tX}\,e^{tY}\right)` | On écrit l'exponentielle d'une somme comme un produit. | We write the exponential of a sum as a product. |
| 2 | `=E\left(e^{tX}\right)E\left(e^{tY}\right)` | X et Y sont indépendantes, donc l'espérance du produit est le produit des espérances. | X and Y are independent, so the mean of the product is the product of the means. |
| 3 | `=M_X(t)\,M_Y(t)` | On reconnaît les deux fonctions génératrices. | We recognise the two generating functions. |

## Vidéo 12 · Moyenne empirique (page 5) et Bienaymé-Tchebychev (page 7)

Page 5, énoncé : `E(\overline{X}_n)=\mu\qquad V(\overline{X}_n)=\sigma^2/n`

| # | Ligne au tableau | Voix FR | Voix EN |
|---|---|---|---|
| 1 | `E(\overline{X}_n)=\dfrac{1}{n}\left(E(X_1)+\cdots+E(X_n)\right)=\dfrac{n\mu}{n}=\mu` | Par linéarité, l'espérance de la moyenne est la moyenne des espérances. | By linearity, the mean of the average is the average of the means. |
| 2 | `V(\overline{X}_n)=\dfrac{1}{n^2}V(X_1+\cdots+X_n)` | Une constante sort de la variance au carré, comme dans la vidéo sept. | A constant comes out of the variance squared, as in video seven. |
| 3 | `=\dfrac{1}{n^2}\left(V(X_1)+\cdots+V(X_n)\right)=\dfrac{n\sigma^2}{n^2}=\dfrac{\sigma^2}{n}` | Les variables sont indépendantes, donc les variances s'additionnent. | The variables are independent, so the variances add up. |

Page 7, énoncé : `P(|X-\mu|\geq a)\leq\sigma^2/a^2`

| # | Ligne au tableau | Voix FR | Voix EN |
|---|---|---|---|
| 1 | `\sigma^2=\sum_x (x-\mu)^2\,p(x)` | On écrit la variance comme une somme de termes positifs. | We write the variance as a sum of positive terms. |
| 2 | `\sigma^2\geq\sum_{|x-\mu|\geq a}(x-\mu)^2\,p(x)` | On ne garde que les valeurs éloignées d'au moins a : la somme diminue. | We keep only the values at least a away: the sum gets smaller. |
| 3 | `\sigma^2\geq\sum_{|x-\mu|\geq a}a^2\,p(x)=a^2\,P(|X-\mu|\geq a)` | Chaque terme gardé vaut au moins a au carré fois p. | Each term kept is at least a squared times p. |
| 4 | `P(|X-\mu|\geq a)\leq\dfrac{\sigma^2}{a^2}` | On divise par a au carré. | We divide by a squared. |

## Vidéo 13 · Loi de l'espérance totale (page 11)

Énoncé : `E(X)=E\left(E(X\mid Y)\right)`

| # | Ligne au tableau | Voix FR | Voix EN |
|---|---|---|---|
| 1 | `E\left(E(X\mid Y)\right)=\sum_y P(Y=y)\sum_x x\,P(X=x\mid Y=y)` | On écrit l'espérance de la variable E de X sachant Y. | We write the mean of the variable E of X given Y. |
| 2 | `=\sum_x x\sum_y P(X=x,\,Y=y)` | Probabilité de y fois probabilité conditionnelle donne la probabilité jointe, puis on échange les sommes. | The probability of y times the conditional probability gives the joint probability, then we swap the sums. |
| 3 | `=\sum_x x\,P(X=x)=E(X)` | La somme sur y des probabilités jointes est la marge de X. | The sum over y of the joint probabilities is the margin of X. |

## Vidéo 11 · Variance d'une somme (page 16)

Énoncé : `V(X+Y)=V(X)+V(Y)+2\,\mathrm{Cov}(X,Y)`

| # | Ligne au tableau | Voix FR | Voix EN |
|---|---|---|---|
| 1 | `V(X+Y)=E\left(\left[(X-E(X))+(Y-E(Y))\right]^2\right)` | On centre chaque variable. | We centre each variable. |
| 2 | `=E\left((X-E(X))^2\right)+E\left((Y-E(Y))^2\right)+2\,E\left((X-E(X))(Y-E(Y))\right)` | On développe a plus b au carré, puis on utilise la linéarité. | We expand a plus b squared, then use linearity. |
| 3 | `=V(X)+V(Y)+2\,\mathrm{Cov}(X,Y)` | On reconnaît les deux variances et la covariance. | We recognise the two variances and the covariance. |

## Vidéos 8 et 10 (si la page arrive avant leur date de sortie)

- Vidéo 8, page 8 : espérance de la loi géométrique, `E(X)=\sum_{k\geq 1}k\,p\,(1-p)^{k-1}=\dfrac{1}{p}` par la somme des
  `P(X\geq k)` (déjà dite à la voix) : lignes `E(X)=\sum_{k\geq 1}P(X\geq k)`, `=\sum_{k\geq 1}(1-p)^{k-1}`,
  `=\dfrac{1}{1-(1-p)}=\dfrac{1}{p}`.
- Vidéo 10, page 19 : espérance de la loi de Pareto par la survie, lignes `S(x)=\left(\dfrac{\theta}{x+\theta}\right)^{\alpha}`,
  `E(X)=\int_0^{\infty}S(x)\,dx`, `=\left[\dfrac{-\theta^{\alpha}(x+\theta)^{1-\alpha}}{\alpha-1}\right]_0^{\infty}=\dfrac{\theta}{\alpha-1}`
  (pour alpha > 1). Attention : l'espérance par la survie n'est démontrée qu'en vidéo 19 ; en vidéo 10, garder
  l'intégrale de x f(x) déjà dite à la voix.
