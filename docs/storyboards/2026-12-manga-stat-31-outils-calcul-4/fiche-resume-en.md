# Math tools 4: Taylor expansions, integrals and changes of variables

Statistics path, video 31 · Prerequisite: video 12, “Math tools 2: lines, powers, exponential and logarithm”

## 1. Taylor expansions

**Definition.** If f is n times differentiable at a, its **Taylor polynomial of order n** at a is the sum, for k from 0 to n, of the terms f⁽ᵏ⁾(a) ÷ k! × (x − a)ᵏ. At order 2:

T₂(x) = f(a) + f′(a) × (x − a) + f″(a) ÷ 2 × (x − a)²

**Where the factorials come from.** We look for P(x) = c₀ + c₁ × x + c₂ × x² that copies f at 0. P(0) = c₀ = f(0); P′(0) = c₁ = f′(0); P″(0) = 2c₂ = f″(0), so c₂ = f″(0) ÷ 2.

**Lagrange remainder (accepted without proof).** If f is n + 1 times differentiable, with continuous derivatives, there is a number c between a and x such that f(x) − Tₙ(x) = f⁽ⁿ⁺¹⁾(c) ÷ (n + 1)! × (x − a)ⁿ⁺¹. We bound this term to bound the error.

| Function | Near 0 |
|---|---|
| eˣ | 1 + x + x² ÷ 2 + x³ ÷ 6 + … |
| ln(1 + x) | x − x² ÷ 2 + x³ ÷ 3 − … |

**Example.** T₂(0.1) = 1 + 0.1 + 0.1² ÷ 2 = 1.105. The error is eᶜ ÷ 6 × 0.001, with eᶜ < 2: it is below 0.00034. So 1.105 < e^0.1 < 1.10534.

## 2. Computing an integral

**Definition.** The integral of a continuous f from a to b is the area between the curve and the axis, counted as negative below the axis. If F is an antiderivative of f (F′ = f), then ∫ₐᵇ f(x) dx = F(b) − F(a).

**Proof.** A(x) is the area between a and x. A step h adds a strip close to a rectangle: A(x + h) − A(x) ≈ f(x) × h. Divide by h and let h tend to 0: A′ = f. A and F differ by a constant, because their difference has zero slope everywhere. Since A(a) = 0, the area is A(b) − A(a) = F(b) − F(a).

| Method | Formula | Where it comes from |
|---|---|---|
| By parts | ∫ₐᵇ u × v′ dx = [u × v]ₐᵇ − ∫ₐᵇ u′ × v dx | integrate (u × v)′ = u′ × v + u × v′ |
| Substitution | ∫ₐᵇ f(g(x)) × g′(x) dx = ∫ f(u) du, from g(a) to g(b) | integrate (F(g(x)))′ = f(g(x)) × g′(x) |

**By parts.** ∫₀² x × e⁻ˣ dx, with u = x and v′ = e⁻ˣ: [−x × e⁻ˣ]₀² + ∫₀² e⁻ˣ dx = −2e⁻² − e⁻² + 1 = 1 − 3e⁻² ≈ 0.594.

**Substitution.** ∫₀² x × e^(−x²) dx, with u = x² and du = 2x dx; the bounds 0 and 2 become 0 and 4: ½ × (1 − e⁻⁴) ≈ 0.4908.

## 3. Two variables and the Jacobian

**Fubini (accepted without proof).** If y goes from g(x) to h(x) when x is fixed, integrate first in y, then in x.

**Jacobian (theorem accepted without proof).** J = ∂x/∂u × ∂y/∂v − ∂x/∂v × ∂y/∂u, and ∬ f dx dy = ∬ f × |J| du dv. For a linear transformation, |J| is the area of the parallelogram that the unit square becomes: |a × d − b × c|.

**Polar coordinates.** x = r × cos θ, y = r × sin θ. J = cos θ × r × cos θ − (−r × sin θ) × sin θ = r × (cos² θ + sin² θ) = r. So **dx dy = r × dr dθ**.

**Where √(2π) comes from.** Let I = ∫ e^(−x²/2) dx over the whole line. I² is the product of two equal integrals, so it is the double integral of e^(−(x² + y²)/2) over the plane. In polar coordinates, I² = 2π × [−e^(−r²/2)] from 0 to infinity = 2π × (0 + 1) = 2π. Since I > 0, I = √(2π) ≈ 2.5066.

## Common mistakes

- Using Taylor far from the point: for ln(1 + x) at x = 2, T₄(2) ≈ −1.333 instead of 1.099.
- Substituting but keeping the old bounds: 0.4323 instead of 0.4908.
- Forgetting the factor r: 6π instead of 9π for the area of the disc of radius 3.

## Exercises and answers

1. √(1 + x) at 0 to order 2, then √1.2? **1 + x ÷ 2 − x² ÷ 8; 1 + 0.1 − 0.005 = 1.095.**
2. Exam style. Actu-Basics Insurance (fictional): P = 1 − e⁻ˣ with x = 0.04, at order 2, and the error? **0.04 − 0.0008 = 3.92%; error below 0.000011.**
3. ∫₀¹ x × eˣ dx? **e − (e − 1) = 1.**
4. Exam style. Mean cost m = ∫ x × (1 ÷ 1,000) × e^(−x/1,000) dx, from 0 to infinity? **1,000 euros.**
5. x = u + v, y = u − v, u and v between 0 and 1: Jacobian and area? **J = −2, |J| = 2, area 2.**
6. ∬ (x² + y²) dx dy over the disc of radius 2? **2π × 4 = 8π ≈ 25.1.**
7. Exam style. Independent standard normal gaps of a shot: probability of being less than R from the centre? **1 − e^(−R²/2); R = 2: about 0.865; R = 0.2: 0.02 − 0.02² ÷ 2 = 0.0198.**

Fictional data, invented for the lesson.
