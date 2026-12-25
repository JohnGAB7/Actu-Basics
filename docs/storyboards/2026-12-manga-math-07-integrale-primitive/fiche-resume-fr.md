# Intégrale, primitive et théorème fondamental de l'analyse

Parcours mathématiques, vidéo 7 · Étape « Fondations » · Prérequis : vidéos 5 (dérivée) et 6 (étude d'une fonction)

## 1. L'intégrale, une aire

**Définition.** f est continue sur [a ; b]. On coupe [a ; b] en n tranches de largeur Δx = (b − a) ÷ n, avec xₖ = a + k × Δx. L'intégrale ∫ₐᵇ f(x) dx est la limite, quand n tend vers l'infini, de la somme des aires f(xₖ) × Δx.

**Signe.** Au-dessus de l'axe, l'aire compte en plus ; au-dessous, elle compte en moins.

| Propriété | Écriture |
|---|---|
| Découpage | intégrale de a à c + intégrale de c à b = intégrale de a à b |
| Coefficient | ∫ₐᵇ k × f(x) dx = k × ∫ₐᵇ f(x) dx |
| Somme | ∫ₐᵇ (f(x) + g(x)) dx = ∫ₐᵇ f(x) dx + ∫ₐᵇ g(x) dx |
| Bornes | de a à a : 0 ; bornes échangées : changement de signe |

**Exemple.** De 0 à 4, ∫ (2x + 1) dx = rectangle 4 × 1 + triangle (4 × 8) ÷ 2 = 4 + 16 = 20.

## 2. Primitives

**Définition.** F est une primitive de f sur un intervalle si F'(x) = f(x) pour tout x. Toutes les autres s'écrivent F(x) + C.

**Pourquoi.** Si F et G sont deux primitives de f, (G − F)' = f − f = 0, donc G − F est constante.

| f(x) | F(x) |
|---|---|
| xⁿ, avec n ≠ −1 | xⁿ⁺¹ ÷ (n + 1) + C |
| 1 ÷ x, avec x > 0 | ln x + C |
| exp(k × x), avec k ≠ 0 | exp(k × x) ÷ k + C |
| u'(x) × exp(u(x)) | exp(u(x)) + C |

**Contrôle.** On dérive toujours sa primitive : on doit retrouver f.

## 3. Théorème fondamental de l'analyse

1. L'aire accumulée A(x), de a jusqu'à x, est dérivable et **A'(x) = f(x)**.
2. Pour toute primitive F de f, **∫ₐᵇ f(x) dx = F(b) − F(a)**, noté [F(x)] entre a et b.

**Idée de la preuve.** Entre x et x + h (h > 0), la tranche d'aire est comprise entre mₕ × h et Mₕ × h, où mₕ et Mₕ sont le minimum et le maximum de f sur la tranche. On divise par h, puis h tend vers 0 : mₕ et Mₕ tendent vers f(x), le taux d'accroissement aussi.

**Valeur moyenne.** m = (1 ÷ (b − a)) × ∫ₐᵇ f(x) dx. Le rectangle de hauteur m a la même aire que f.

**Exemple.** De 1 à 3, ∫ (3x² − 4x + 2) dx = F(3) − F(1) avec F(x) = x³ − 2x² + 2x, soit 15 − 1 = 14.

## Erreurs fréquentes

- Croire qu'une intégrale est toujours positive : de −1 à 1, ∫ x dx = 0.
- Multiplier au lieu de diviser : une primitive de exp(3x) est exp(3x) ÷ 3, et non 3 × exp(3x).
- Oublier la borne du bas quand elle vaut 0 : de 0 à 2, ∫ exp(x) dx = exp(2) − 1, car exp(0) = 1.
- Prendre le produit des primitives pour la primitive d'un produit.

## Exercices et réponses

1. De 0 à 6, ∫ (x ÷ 2 + 1) dx, par la géométrie ? **6 + 9 = 15.**
2. ∫ f = 5 de 0 à 2 et ∫ f = 9 de 0 à 6. Intégrale de 2 × f(x) + 1 de 2 à 6 ? **2 × 4 + 4 = 12.**
3. Type examen. De −2 à 3, intégrale de |x| ? **2 + 4,5 = 6,5.**
4. Primitives de 8x³ − 6x + 1 ? **2x⁴ − 3x² + x + C.**
5. Pour x > 0, primitive de 1 ÷ x² + 4 ÷ x qui vaut 2 en 1 ? **−1 ÷ x + 4 × ln x + 3.**
6. Type examen. Une primitive de x × exp(x²) ? **exp(x²) ÷ 2.**
7. De 0 à 2, ∫ (x³ + 2x) dx ? **4 + 4 = 8.**
8. Valeur moyenne de 6 ÷ x sur [1 ; 4] ? **2 × ln 4, environ 2,77.**
9. Type examen. Pour quel c l'intégrale de c × (2x − x²), de 0 à 2, vaut-elle 1 ? **c × 4/3 = 1, donc c = 3/4.**
10. Type examen. Actu-Basics Assurance (entreprise fictive) reçoit r(t) = 60t − 10t² dossiers par jour, de t = 0 à t = 6. Total et moyenne ? **30 × 36 − (10/3) × 216 = 360 dossiers, soit 60 par jour.**
