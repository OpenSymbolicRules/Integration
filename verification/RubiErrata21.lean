import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Pow.Complex
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Integration issue 21: the replacements of the Rubi rules with unused pattern
variables. The integration parameter is real and the values may be complex. Each
substitution theorem assumes a function `P` whose derivative at the substitution
point is the residual integrand, and differentiates the replacement at `x`.
Integer exponents of the source (odd `m`, integer `n` and `p`) are integer powers.
`g` and `f` stand for the constant that Rubi's `FreeFactors` returns (1 in Rubi);
the theorems hold for any nonzero real value. -/
noncomputable section
namespace Issue21
open Filter Topology

private lemma subst {P : ℝ → ℂ} {U : ℝ → ℝ} {R K : ℂ} {u' x : ℝ}
    (hU : HasDerivAt U u' x) (hP : HasDerivAt P R (U x)) :
    HasDerivAt (fun t => K * P (U t)) (K * ((u' : ℂ) * R)) x := by
  have h := (hP.scomp x hU).const_mul K
  simpa [Function.comp_def, Complex.real_smul] using h

private lemma affine (d e x : ℝ) : HasDerivAt (fun t => d + e*t) e x := by
  simpa using ((hasDerivAt_id x).const_mul e).const_add d

private lemma sinSlope (d e x : ℝ) :
    HasDerivAt (fun t => Real.sin (d+e*t)) (1*e*Real.cos (d+e*x)) x := by
  exact ((Real.hasDerivAt_sin (d+e*x)).comp x (affine d e x)).congr_deriv (by ring : Real.cos (d+e*x) * e = 1*e*Real.cos (d+e*x))

private lemma cosSlope (d e x : ℝ) :
    HasDerivAt (fun t => Real.cos (d+e*t)) (-1*e*Real.sin (d+e*x)) x := by
  exact ((Real.hasDerivAt_cos (d+e*x)).comp x (affine d e x)).congr_deriv
    (by ring : -Real.sin (d+e*x) * e = -1*e*Real.sin (d+e*x))

private lemma oddPow {z : ℂ} (hz : z ≠ 0) (k : ℤ) : z^(2*k+1) = (z^2)^k * z := by
  rw [zpow_add_one₀ hz, zpow_mul, zpow_ofNat]

private lemma circle (t : ℝ) : Real.sin t ^ 2 + Real.cos t ^ 2 = 1 := Real.sin_sq_add_cos_sq t
private lemma circle' (t : ℝ) : Real.cos t ^ 2 + Real.sin t ^ 2 = 1 := Real.cos_sq_add_sin_sq t

/-! ### 4.1.0.2: maintenance 16, release 18 -/

/-- `(a Sec)^m (b Tan)^n` with `n = 2k+1`: the replacement
`a b^n/f Subst[Int[(a x)^(m-1) (-1+x^2)^((n-1)/2), x], x, Sec[e+f x]]`. -/
theorem secTan {P : ℝ → ℂ} {a b m : ℂ} {e f x : ℝ} (k : ℤ)
    (ha : a ≠ 0) (hf : f ≠ 0) (hc : Real.cos (e+f*x) ≠ 0) (hs : Real.sin (e+f*x) ≠ 0)
    (hP : HasDerivAt P ((a*((Real.cos (e+f*x))⁻¹ : ℝ))^(m-1) *
        ((-1 + (Real.cos (e+f*x))⁻¹^2 : ℝ) : ℂ)^((((2*k+1 : ℤ) : ℂ) - 1)/2))
      (Real.cos (e+f*x))⁻¹) :
    HasDerivAt (fun t => a*b^(2*k+1)/f * P (Real.cos (e+f*t))⁻¹)
      ((a*((Real.cos (e+f*x))⁻¹ : ℝ))^m * (b*(Real.tan (e+f*x) : ℂ))^(2*k+1)) x := by
  set C := Real.cos (e+f*x)
  set S := Real.sin (e+f*x)
  have hU : HasDerivAt (fun t => (Real.cos (e+f*t))⁻¹) (f*S/C^2) x := by
    have h := ((cosSlope e f x).inv hc)
    convert h using 1; simp only [S, C]; ring
  have h := subst (K := a*b^(2*k+1)/f) hU hP
  apply h.congr_deriv
  have hk : (((2*k+1 : ℤ) : ℂ) - 1)/2 = ((k : ℤ) : ℂ) := by push_cast; ring
  have hT : Real.tan (e+f*x) = S/C := Real.tan_eq_sin_div_cos _
  have hsq : -1 + C⁻¹^2 = (S/C)^2 := by
    field_simp; linarith [circle (e+f*x)]
  have hC : (C : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hc
  have hS : (S : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hs
  have hf' : (f : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hf
  have haU : a*((C⁻¹ : ℝ) : ℂ) ≠ 0 := mul_ne_zero ha (by simpa using inv_ne_zero hc)
  rw [hk, Complex.cpow_intCast, hsq, Complex.cpow_sub _ _ haU, Complex.cpow_one, hT, mul_zpow]
  push_cast
  rw [oddPow (div_ne_zero hS hC)]
  field_simp

/-! ### 4.1.9: maintenance 43, 44, 47, 48; release 25, 26, 35, 36

`V` is the substituted function (`Sin` or `Cos` of `d + e x`) and `w` the other one,
with `V' = s e w`. With `n2 = 2 n` the trinomial `a + b (f V)^n + c (f V)^n2` is
`W V` for `W y = (a + b (f y)^n + c (f y)^(2 n))^p`; `W` is arbitrary. -/

/-- `tan^m` under `Sin` and `cot^m` under `Cos`, `m = 2k+1`: the replacement
`s g^(m+1)/e Subst[Int[x^m W(g x)/(1 - g^2 x^2)^((m+1)/2), x], x, V/g]`. -/
theorem oddDirect {P W : ℝ → ℂ} {V : ℝ → ℝ} {s e g w x : ℝ} (k : ℤ)
    (hss : s*s = 1) (he : e ≠ 0) (hg : g ≠ 0) (hw : w ≠ 0) (hcirc : V x^2 + w^2 = 1)
    (hV : HasDerivAt V (s*e*w) x)
    (hP : HasDerivAt P ((((V x/g)^(2*k+1) / (1 - g^2*(V x/g)^2)^(k+1) : ℝ) : ℂ) *
      W (g*(V x/g))) (V x/g)) :
    HasDerivAt (fun t => ((s*g^(2*k+2)/e : ℝ) : ℂ) * P (V t/g))
      ((((V x/w)^(2*k+1) : ℝ) : ℂ) * W (V x)) x := by
  have h := subst (K := ((s*g^(2*k+2)/e : ℝ) : ℂ)) (hV.div_const g) hP
  apply h.congr_deriv
  have hgV : g*(V x/g) = V x := by field_simp
  have hw2 : 1 - g^2*(V x/g)^2 = w^2 := by rw [← mul_pow, hgV]; linarith
  rw [hgV, hw2, ← mul_assoc, ← mul_assoc]
  congr 1
  have hreal : s*g^(2*k+2)/e * (s*e*w/g) * ((V x/g)^(2*k+1) / (w^2)^(k+1)) = (V x/w)^(2*k+1) := by
    rw [show (2:ℤ)*k+2 = (2*k+1)+1 by ring, zpow_add_one₀ hg, div_zpow, div_zpow,
      ← zpow_natCast, ← zpow_mul, show ((2:ℕ):ℤ)*(k+1) = (2*k+1)+1 by push_cast; ring,
      zpow_add_one₀ hw]
    have h1 := zpow_ne_zero (2*k+1) hg
    have h2 := zpow_ne_zero (2*k+1) hw
    field_simp
    linear_combination (V x)^(2*k+1) * hss
  exact_mod_cast hreal

/-- `cot^m` under `Sin` and `tan^m` under `Cos`, `m = 2k+1`: the replacement
`s g^(1-m)/e Subst[Int[(1 - g^2 x^2)^((m-1)/2) W(g x)/x^m, x], x, V/g]`. -/
theorem oddReciprocal {P W : ℝ → ℂ} {V : ℝ → ℝ} {s e g w x : ℝ} (k : ℤ)
    (hss : s*s = 1) (he : e ≠ 0) (hg : g ≠ 0) (hv : V x ≠ 0) (hw : w ≠ 0) (hcirc : V x^2 + w^2 = 1)
    (hV : HasDerivAt V (s*e*w) x)
    (hP : HasDerivAt P ((((1 - g^2*(V x/g)^2)^k / (V x/g)^(2*k+1) : ℝ) : ℂ) *
      W (g*(V x/g))) (V x/g)) :
    HasDerivAt (fun t => ((s*g^(1-(2*k+1))/e : ℝ) : ℂ) * P (V t/g))
      ((((w/V x)^(2*k+1) : ℝ) : ℂ) * W (V x)) x := by
  have h := subst (K := ((s*g^(1-(2*k+1))/e : ℝ) : ℂ)) (hV.div_const g) hP
  apply h.congr_deriv
  have hgV : g*(V x/g) = V x := by field_simp
  have hw2 : 1 - g^2*(V x/g)^2 = w^2 := by rw [← mul_pow, hgV]; linarith
  rw [hgV, hw2, ← mul_assoc, ← mul_assoc]
  congr 1
  have hreal : s*g^(1-(2*k+1))/e * (s*e*w/g) * ((w^2)^k / (V x/g)^(2*k+1)) = (w/V x)^(2*k+1) := by
    rw [show (1:ℤ)-(2*k+1) = -(2*k+1)+1 by ring, zpow_add_one₀ hg, zpow_neg, div_zpow, div_zpow,
      ← zpow_natCast, ← zpow_mul, zpow_add_one₀ hw]
    have h1 := zpow_ne_zero (2*k+1) hg
    have h2 := zpow_ne_zero (2*k+1) hv
    push_cast
    field_simp
    linear_combination hss
  exact_mod_cast hreal

/-- 4.1.9 maintenance 43, release 25: `tan^m` with `(f Sin)^n` and `(f Sin)^n2`. -/
theorem tanSine {P W : ℝ → ℂ} {d e g x : ℝ} (k : ℤ) (he : e ≠ 0) (hg : g ≠ 0)
    (hc : Real.cos (d+e*x) ≠ 0)
    (hP : HasDerivAt P ((((Real.sin (d+e*x)/g)^(2*k+1) /
      (1 - g^2*(Real.sin (d+e*x)/g)^2)^(k+1) : ℝ) : ℂ) * W (g*(Real.sin (d+e*x)/g)))
      (Real.sin (d+e*x)/g)) :
    HasDerivAt (fun t => ((1*g^(2*k+2)/e : ℝ) : ℂ) * P (Real.sin (d+e*t)/g))
      (((Real.tan (d+e*x)^(2*k+1) : ℝ) : ℂ) * W (Real.sin (d+e*x))) x := by
  rw [Real.tan_eq_sin_div_cos]
  exact oddDirect k (by norm_num) he hg hc (circle _) (sinSlope d e x) hP

/-- 4.1.9 maintenance 44, release 26: `cot^m` with `(f Cos)^n` and `(f Cos)^n2`. -/
theorem cotCosine {P W : ℝ → ℂ} {d e g x : ℝ} (k : ℤ) (he : e ≠ 0) (hg : g ≠ 0)
    (hs : Real.sin (d+e*x) ≠ 0)
    (hP : HasDerivAt P ((((Real.cos (d+e*x)/g)^(2*k+1) /
      (1 - g^2*(Real.cos (d+e*x)/g)^2)^(k+1) : ℝ) : ℂ) * W (g*(Real.cos (d+e*x)/g)))
      (Real.cos (d+e*x)/g)) :
    HasDerivAt (fun t => ((-1*g^(2*k+2)/e : ℝ) : ℂ) * P (Real.cos (d+e*t)/g))
      (((Real.cot (d+e*x)^(2*k+1) : ℝ) : ℂ) * W (Real.cos (d+e*x))) x := by
  rw [Real.cot_eq_cos_div_sin]
  exact oddDirect k (by norm_num) he hg hs (circle' _) (cosSlope d e x) hP

/-- 4.1.9 maintenance 47, release 35: `cot^m` with `(f Sin)^n` and `(f Sin)^n2`. -/
theorem cotSine {P W : ℝ → ℂ} {d e g x : ℝ} (k : ℤ) (he : e ≠ 0) (hg : g ≠ 0)
    (hs : Real.sin (d+e*x) ≠ 0) (hc : Real.cos (d+e*x) ≠ 0)
    (hP : HasDerivAt P ((((1 - g^2*(Real.sin (d+e*x)/g)^2)^k /
      (Real.sin (d+e*x)/g)^(2*k+1) : ℝ) : ℂ) * W (g*(Real.sin (d+e*x)/g)))
      (Real.sin (d+e*x)/g)) :
    HasDerivAt (fun t => ((1*g^(1-(2*k+1))/e : ℝ) : ℂ) * P (Real.sin (d+e*t)/g))
      (((Real.cot (d+e*x)^(2*k+1) : ℝ) : ℂ) * W (Real.sin (d+e*x))) x := by
  rw [Real.cot_eq_cos_div_sin]
  exact oddReciprocal k (by norm_num) he hg hs hc (circle _) (sinSlope d e x) hP

/-- 4.1.9 maintenance 48, release 36: `tan^m` with `(f Cos)^n` and `(f Cos)^n2`. -/
theorem tanCosine {P W : ℝ → ℂ} {d e g x : ℝ} (k : ℤ) (he : e ≠ 0) (hg : g ≠ 0)
    (hs : Real.sin (d+e*x) ≠ 0) (hc : Real.cos (d+e*x) ≠ 0)
    (hP : HasDerivAt P ((((1 - g^2*(Real.cos (d+e*x)/g)^2)^k /
      (Real.cos (d+e*x)/g)^(2*k+1) : ℝ) : ℂ) * W (g*(Real.cos (d+e*x)/g)))
      (Real.cos (d+e*x)/g)) :
    HasDerivAt (fun t => ((-1*g^(1-(2*k+1))/e : ℝ) : ℂ) * P (Real.cos (d+e*t)/g))
      (((Real.tan (d+e*x)^(2*k+1) : ℝ) : ℂ) * W (Real.cos (d+e*x))) x := by
  rw [Real.tan_eq_sin_div_cos]
  exact oddReciprocal k (by norm_num) he hg hc hs (circle' _) (cosSlope d e x) hP

/-! ### 4.5.9: maintenance 19, 20, 23, 24, 26; release 7, 8, 17, 18, 20

`V` is `Cos` (for `Sec`) or `Sin` (for `Csc`), `w` the other function and `n`, `p`
integers, so `Sec^n = V^(-n)`. -/

private lemma trin {V : ℂ} (hV : V ≠ 0) (a b c : ℂ) (n p : ℤ) :
    (c + b*V^n + a*V^(2*n))^p / V^(2*n*p) = (a + b*V^(-n) + c*V^(-(2*n)))^p := by
  have hY := zpow_ne_zero n hV
  rw [show (2:ℤ)*n = n+n by ring, zpow_mul, ← div_zpow, zpow_neg, zpow_neg, zpow_add₀ hV]
  congr 1
  field_simp
  ring

private lemma regroup {A B C D R E Q : ℂ} (hD : D ≠ 0) (hE : E ≠ 0)
    (h : A*B*C*E = R*D) : A*(B*(C*Q/D)) = R*(Q/E) := by
  field_simp
  linear_combination Q*h

/-- `Sin^m` with `Sec` (`V = Cos`, `s = -1`) and `Cos^m` with `Csc` (`V = Sin`,
`s = 1`), `m = 2k+1`: the replacement
`s f/e Subst[Int[(1-f^2 x^2)^((m-1)/2) (c + b (f x)^n + a (f x)^(2n))^p/(f x)^(2np), x], x, V/f]`. -/
theorem secPower {P : ℝ → ℂ} {V : ℝ → ℝ} {a b c : ℂ} {s e f w x : ℝ} (k n p : ℤ)
    (hss : s*s = 1) (he : e ≠ 0) (hf : f ≠ 0) (hv : V x ≠ 0) (hw : w ≠ 0)
    (hcirc : V x^2 + w^2 = 1) (hV : HasDerivAt V (s*e*w) x)
    (hP : HasDerivAt P ((((1 - f^2*(V x/f)^2)^k : ℝ) : ℂ) *
      (c + b*((f*(V x/f) : ℝ) : ℂ)^n + a*((f*(V x/f) : ℝ) : ℂ)^(2*n))^p /
      ((f*(V x/f) : ℝ) : ℂ)^(2*n*p)) (V x/f)) :
    HasDerivAt (fun t => ((s*f/e : ℝ) : ℂ) * P (V t/f))
      (((w^(2*k+1) : ℝ) : ℂ) * (a + b*(V x : ℂ)^(-n) + c*(V x : ℂ)^(-(2*n)))^p) x := by
  have h := subst (K := ((s*f/e : ℝ) : ℂ)) (hV.div_const f) hP
  apply h.congr_deriv
  have hfV : f*(V x/f) = V x := by field_simp
  have hw2 : 1 - f^2*(V x/f)^2 = w^2 := by rw [← mul_pow, hfV]; linarith
  have hv' : (V x : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hv
  rw [hfV, hw2, ← trin hv']
  apply regroup (zpow_ne_zero _ hv') (zpow_ne_zero _ hv')
  have hreal : s*f/e * (s*e*w/f) * (w^2)^k = w^(2*k+1) := by
    rw [← zpow_natCast, ← zpow_mul, zpow_add_one₀ hw]
    push_cast
    field_simp
    linear_combination hss
  have := congrArg (fun r : ℝ => (r : ℂ)) hreal
  push_cast at this ⊢
  rw [this]

/-- `Tan^m` with `Sec` (`V = Cos`, `s = -1`) and `Cot^m` with `Csc` (`V = Sin`,
`s = 1`), `m = 2k+1`: the replacement
`s/(e f^(m+2np-1)) Subst[Int[(1-f^2 x^2)^((m-1)/2) (c + b (f x)^n + a (f x)^(2n))^p/x^(m+2np), x], x, V/f]`. -/
theorem secRatio {P : ℝ → ℂ} {V : ℝ → ℝ} {a b c : ℂ} {s e f w x : ℝ} (k n p : ℤ)
    (hss : s*s = 1) (he : e ≠ 0) (hf : f ≠ 0) (hv : V x ≠ 0) (hw : w ≠ 0)
    (hcirc : V x^2 + w^2 = 1) (hV : HasDerivAt V (s*e*w) x)
    (hP : HasDerivAt P ((((1 - f^2*(V x/f)^2)^k : ℝ) : ℂ) *
      (c + b*((f*(V x/f) : ℝ) : ℂ)^n + a*((f*(V x/f) : ℝ) : ℂ)^(2*n))^p /
      (((V x/f)^(2*k+1+2*n*p) : ℝ) : ℂ)) (V x/f)) :
    HasDerivAt (fun t => ((s/(e*f^(2*k+1+2*n*p-1)) : ℝ) : ℂ) * P (V t/f))
      ((((w/V x)^(2*k+1) : ℝ) : ℂ) * (a + b*(V x : ℂ)^(-n) + c*(V x : ℂ)^(-(2*n)))^p) x := by
  have h := subst (K := ((s/(e*f^(2*k+1+2*n*p-1)) : ℝ) : ℂ)) (hV.div_const f) hP
  apply h.congr_deriv
  have hfV : f*(V x/f) = V x := by field_simp
  have hw2 : 1 - f^2*(V x/f)^2 = w^2 := by rw [← mul_pow, hfV]; linarith
  have hv' : (V x : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hv
  rw [hfV, hw2, ← trin hv']
  apply regroup (by exact_mod_cast zpow_ne_zero _ (div_ne_zero hv hf)) (zpow_ne_zero _ hv')
  have hreal : s/(e*f^(2*k+1+2*n*p-1)) * (s*e*w/f) * (w^2)^k * V x^(2*n*p) =
      (w/V x)^(2*k+1) * (V x/f)^(2*k+1+2*n*p) := by
    rw [← zpow_natCast, ← zpow_mul, div_zpow, div_zpow, show 2*k+1+2*n*p-1 = 2*k+2*n*p by ring,
      show 2*k+1+2*n*p = (2*k+2*n*p)+1 by ring, zpow_add_one₀ hf, zpow_add_one₀ hv,
      zpow_add₀ hv, show ((2:ℕ):ℤ)*k = 2*k by push_cast; ring, zpow_add_one₀ hw]
    have hC : V x^(2*k+2*n*p) = V x^(2*k) * V x^(2*n*p) := zpow_add₀ hv _ _
    have := zpow_ne_zero (2*k) hv
    have := zpow_ne_zero (2*k+2*n*p) hf
    field_simp
    linear_combination V x^(2*n*p) * V x^(2*k) * hss - hC
  have := congrArg (fun r : ℝ => (r : ℂ)) hreal
  push_cast at this ⊢
  rw [this]

/-- 4.5.9 maintenance 19, release 7: `Sin^m (a + b Sec^n + c Sec^(2n))^p`. -/
theorem sinSec {P : ℝ → ℂ} {a b c : ℂ} {d e f x : ℝ} (k n p : ℤ) (he : e ≠ 0) (hf : f ≠ 0)
    (hs : Real.sin (d+e*x) ≠ 0) (hc : Real.cos (d+e*x) ≠ 0)
    (hP : HasDerivAt P ((((1 - f^2*(Real.cos (d+e*x)/f)^2)^k : ℝ) : ℂ) *
      (c + b*((f*(Real.cos (d+e*x)/f) : ℝ) : ℂ)^n + a*((f*(Real.cos (d+e*x)/f) : ℝ) : ℂ)^(2*n))^p /
      ((f*(Real.cos (d+e*x)/f) : ℝ) : ℂ)^(2*n*p)) (Real.cos (d+e*x)/f)) :
    HasDerivAt (fun t => ((-1*f/e : ℝ) : ℂ) * P (Real.cos (d+e*t)/f))
      (((Real.sin (d+e*x)^(2*k+1) : ℝ) : ℂ) * (a + b*((Real.cos (d+e*x) : ℝ) : ℂ)^(-n) + c*((Real.cos (d+e*x) : ℝ) : ℂ)^(-(2*n)))^p) x := by
  exact secPower k n p (by norm_num) he hf hc hs (circle' _) (cosSlope d e x) hP

/-- 4.5.9 maintenance 20, release 8: `Cos^m (a + b Csc^n + c Csc^(2n))^p`. -/
theorem cosCsc {P : ℝ → ℂ} {a b c : ℂ} {d e f x : ℝ} (k n p : ℤ) (he : e ≠ 0) (hf : f ≠ 0)
    (hs : Real.sin (d+e*x) ≠ 0) (hc : Real.cos (d+e*x) ≠ 0)
    (hP : HasDerivAt P ((((1 - f^2*(Real.sin (d+e*x)/f)^2)^k : ℝ) : ℂ) *
      (c + b*((f*(Real.sin (d+e*x)/f) : ℝ) : ℂ)^n + a*((f*(Real.sin (d+e*x)/f) : ℝ) : ℂ)^(2*n))^p /
      ((f*(Real.sin (d+e*x)/f) : ℝ) : ℂ)^(2*n*p)) (Real.sin (d+e*x)/f)) :
    HasDerivAt (fun t => ((1*f/e : ℝ) : ℂ) * P (Real.sin (d+e*t)/f))
      (((Real.cos (d+e*x)^(2*k+1) : ℝ) : ℂ) * (a + b*((Real.sin (d+e*x) : ℝ) : ℂ)^(-n) + c*((Real.sin (d+e*x) : ℝ) : ℂ)^(-(2*n)))^p) x := by
  exact secPower k n p (by norm_num) he hf hs hc (circle _) (sinSlope d e x) hP

/-- 4.5.9 maintenance 23, release 17: `Tan^m (a + b Sec^n + c Sec^(2n))^p`. -/
theorem tanSec {P : ℝ → ℂ} {a b c : ℂ} {d e f x : ℝ} (k n p : ℤ) (he : e ≠ 0) (hf : f ≠ 0)
    (hs : Real.sin (d+e*x) ≠ 0) (hc : Real.cos (d+e*x) ≠ 0)
    (hP : HasDerivAt P ((((1 - f^2*(Real.cos (d+e*x)/f)^2)^k : ℝ) : ℂ) *
      (c + b*((f*(Real.cos (d+e*x)/f) : ℝ) : ℂ)^n + a*((f*(Real.cos (d+e*x)/f) : ℝ) : ℂ)^(2*n))^p /
      (((Real.cos (d+e*x)/f)^(2*k+1+2*n*p) : ℝ) : ℂ)) (Real.cos (d+e*x)/f)) :
    HasDerivAt (fun t => ((-1/(e*f^(2*k+1+2*n*p-1)) : ℝ) : ℂ) * P (Real.cos (d+e*t)/f))
      (((Real.tan (d+e*x)^(2*k+1) : ℝ) : ℂ) * (a + b*((Real.cos (d+e*x) : ℝ) : ℂ)^(-n) + c*((Real.cos (d+e*x) : ℝ) : ℂ)^(-(2*n)))^p) x := by
  rw [Real.tan_eq_sin_div_cos]
  exact secRatio k n p (by norm_num) he hf hc hs (circle' _) (cosSlope d e x) hP

/-- 4.5.9 maintenance 24, release 18: `Cot^m (a + b Csc^n + c Csc^(2n))^p`; the replacement pattern has `Csc` in both terms. -/
theorem cotCsc {P : ℝ → ℂ} {a b c : ℂ} {d e f x : ℝ} (k n p : ℤ) (he : e ≠ 0) (hf : f ≠ 0)
    (hs : Real.sin (d+e*x) ≠ 0) (hc : Real.cos (d+e*x) ≠ 0)
    (hP : HasDerivAt P ((((1 - f^2*(Real.sin (d+e*x)/f)^2)^k : ℝ) : ℂ) *
      (c + b*((f*(Real.sin (d+e*x)/f) : ℝ) : ℂ)^n + a*((f*(Real.sin (d+e*x)/f) : ℝ) : ℂ)^(2*n))^p /
      (((Real.sin (d+e*x)/f)^(2*k+1+2*n*p) : ℝ) : ℂ)) (Real.sin (d+e*x)/f)) :
    HasDerivAt (fun t => ((1/(e*f^(2*k+1+2*n*p-1)) : ℝ) : ℂ) * P (Real.sin (d+e*t)/f))
      (((Real.cot (d+e*x)^(2*k+1) : ℝ) : ℂ) * (a + b*((Real.sin (d+e*x) : ℝ) : ℂ)^(-n) + c*((Real.sin (d+e*x) : ℝ) : ℂ)^(-(2*n)))^p) x := by
  rw [Real.cot_eq_cos_div_sin]
  exact secRatio k n p (by norm_num) he hf hs hc (circle _) (sinSlope d e x) hP

private lemma cotSlope (d e x : ℝ) (hs : Real.sin (d+e*x) ≠ 0) :
    HasDerivAt (fun t => Real.cot (d+e*t)) (-1*e*(Real.sin (d+e*x))⁻¹^2) x := by
  have h := (cosSlope d e x).div (sinSlope d e x) hs
  have hf : (fun t => Real.cot (d+e*t)) = fun t => Real.cos (d+e*t) / Real.sin (d+e*t) :=
    funext fun t => Real.cot_eq_cos_div_sin _
  rw [hf]
  apply h.congr_deriv
  field_simp
  linear_combination -e * circle (d+e*x)

/-- 4.5.9 maintenance 26, release 20: `Cot^m` with `Csc^n` and `Csc^(2n)`, `m = 2j`,
`n = 2l`. The replacement substitutes `u = Cot/f`, with `Csc^2 = 1 + Cot^2`:
`-f^(m+1)/e Subst[Int[x^m (a + b (1+f^2 x^2)^(n/2) + c (1+f^2 x^2)^n)^p/(1+f^2 x^2), x], x, Cot/f]`. -/
theorem cotEven {P : ℝ → ℂ} {a b c p : ℂ} {d e f x : ℝ} (j l : ℤ)
    (he : e ≠ 0) (hf : f ≠ 0) (hs : Real.sin (d+e*x) ≠ 0)
    (hP : HasDerivAt P ((((Real.cot (d+e*x)/f)^(2*j) /
      (1 + f^2*(Real.cot (d+e*x)/f)^2) : ℝ) : ℂ) *
      (a + b*(((1 + f^2*(Real.cot (d+e*x)/f)^2)^l : ℝ) : ℂ) +
        c*(((1 + f^2*(Real.cot (d+e*x)/f)^2)^(2*l) : ℝ) : ℂ))^p) (Real.cot (d+e*x)/f)) :
    HasDerivAt (fun t => ((-f^(2*j+1)/e : ℝ) : ℂ) * P (Real.cot (d+e*t)/f))
      (((Real.cot (d+e*x)^(2*j) : ℝ) : ℂ) *
        (a + b*(((Real.sin (d+e*x))⁻¹^(2*l) : ℝ) : ℂ) +
          c*(((Real.sin (d+e*x))⁻¹^(2*(2*l)) : ℝ) : ℂ))^p) x := by
  set T := Real.cot (d+e*x)
  set S := Real.sin (d+e*x)
  have hcsc : 1 + f^2*(T/f)^2 = S⁻¹^2 := by
    have hT : T = Real.cos (d+e*x) / S := Real.cot_eq_cos_div_sin _
    have hcirc : Real.cos (d+e*x)^2 + S^2 = 1 := circle' _
    rw [hT]; field_simp; linear_combination hcirc
  have h := subst (K := ((-f^(2*j+1)/e : ℝ) : ℂ)) ((cotSlope d e x hs).div_const f) hP
  apply h.congr_deriv
  rw [hcsc, ← zpow_natCast, ← zpow_mul, ← zpow_mul, ← mul_assoc, ← mul_assoc]
  congr 1
  · have hreal : -f^(2*j+1)/e * (-1*e*S⁻¹^2/f) * ((T/f)^(2*j) / S⁻¹^((2:ℕ):ℤ)) = T^(2*j) := by
      rw [zpow_add_one₀ hf, div_zpow, zpow_natCast]
      have := zpow_ne_zero (2*j) hf
      have : S⁻¹ ≠ 0 := inv_ne_zero hs
      field_simp
    exact_mod_cast hreal

/-! ### 1.2.2.1: release 5 -/

/-- With `b^2 = 4ac`, `2cd = be`, `q = 2j+1` and `y = x^n`, the integrand factor
`(d + e y)^q (a + b y + c y^n2)^p` with `n2 = 2n` equals the replacement's
`e^(q-1)/c^((q-1)/2) (d + e y) (a + b y + c y^2)^(p+(q-1)/2)`. -/
theorem quarticFactor {a b c d e p y : ℂ} (j : ℤ) (hc : c ≠ 0) (he : e ≠ 0)
    (hb : 2*c*d = b*e) (ha : b^2 = 4*a*c) (hT : a + b*y + c*y^2 ≠ 0) :
    e^(2*j)/c^j * ((d+e*y) * (a+b*y+c*y^2)^(p + (((2*j+1 : ℤ) : ℂ) - 1)/2)) =
      (d+e*y)^(2*j+1) * (a+b*y+c*y^2)^p := by
  set T := a+b*y+c*y^2
  have hsq : e^2*T = c*(d+e*y)^2 := by
    have h4 : 4*c*(e^2*T - c*(d+e*y)^2) = 0 := by
      simp only [T]; linear_combination (-e^2) * ha - (e*b + 2*c*d + 4*c*e*y) * hb
    have := (mul_eq_zero.mp h4).resolve_left (mul_ne_zero (by norm_num) hc)
    linear_combination this
  have hd : d + e*y ≠ 0 := by
    intro h0
    rw [h0] at hsq
    exact hT (by simpa [he] using hsq)
  have hTj : T^j = c^j * (d+e*y)^(2*j) / e^(2*j) := by
    rw [show T = c*(d+e*y)^2/e^2 by field_simp; linear_combination hsq, div_zpow, mul_zpow,
      ← zpow_natCast, ← zpow_mul, ← zpow_natCast e, ← zpow_mul]
    push_cast; ring_nf
  rw [show (((2*j+1 : ℤ) : ℂ) - 1)/2 = ((j : ℤ) : ℂ) by push_cast; ring, Complex.cpow_add _ _ hT,
    Complex.cpow_intCast, hTj, zpow_add_one₀ hd]
  have := zpow_ne_zero j hc
  have := zpow_ne_zero (2*j) he
  field_simp

/-! ### 1.4.1: maintenance 107, release 63 -/

private lemma scalePow {r : ℝ} (hr : 0 < r) {z : ℂ} (hz : z ≠ 0) (m : ℂ) :
    ((r:ℂ)*z)^m = (r:ℂ)^m * z^m := by
  have hr' : (r:ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hr.ne'
  rw [Complex.cpow_def_of_ne_zero (mul_ne_zero hr' hz), Complex.log_ofReal_mul hr hz,
    add_mul, Complex.exp_add, Complex.cpow_def_of_ne_zero hr', Complex.cpow_def_of_ne_zero hz,
    Complex.ofReal_log hr.le]

private lemma nonzeroPow {z : ℂ} (hz : z ≠ 0) (m : ℂ) : z^m ≠ 0 :=
  Complex.cpow_ne_zero_iff.mpr (Or.inl hz)

private lemma sameRay {x : ℝ} (hx : x ≠ 0) : ∀ᶠ y in 𝓝 x, 0 < y/x := by
  have h : ContinuousAt (fun y : ℝ => y/x) x := by fun_prop
  exact h.eventually (lt_mem_nhds (show 0 < x/x by simp [hx]))

/-- The factor `(f x)^m/x^m` that the replacement extracts from `(f x)^m`. -/
def monomialFactor (f m : ℂ) (t : ℝ) : ℂ := (f*t)^m / (t:ℂ)^m

private lemma monomialFactor_locally {x : ℝ} {f : ℂ} (hx : x ≠ 0) (hf : f ≠ 0) (m : ℂ) :
    ∀ᶠ t in 𝓝 x, monomialFactor f m t = monomialFactor f m x := by
  have scale (r : ℝ) (hr : 0 < r) : monomialFactor f m (r*x) = monomialFactor f m x := by
    have hx' := Complex.ofReal_ne_zero.mpr hx
    have hr' := Complex.ofReal_ne_zero.mpr hr.ne'
    unfold monomialFactor
    rw [Complex.ofReal_mul, mul_left_comm f (r:ℂ) (x:ℂ), scalePow hr (mul_ne_zero hf hx'),
      scalePow hr hx']
    field_simp [nonzeroPow hr' m, nonzeroPow hx' m]
  filter_upwards [sameRay hx] with y hr
  simpa only [div_mul_cancel₀ y hx] using scale (y/x) hr

/-- `r` is the value at `x` of the other factor `(e (a + b x^n)/(c + d x^n))^p`; the
factor is locally constant on both signs of `x`. -/
theorem monomial {P : ℝ → ℂ} {f m r : ℂ} {x : ℝ} (hx : x ≠ 0) (hf : f ≠ 0)
    (hP : HasDerivAt P ((x:ℂ)^m * r) x) :
    HasDerivAt (fun t => monomialFactor f m t * P t) ((f*x)^m * r) x := by
  have hx' := Complex.ofReal_ne_zero.mpr hx
  have h := hP.const_mul (monomialFactor f m x)
  rw [← mul_assoc, monomialFactor, div_mul_cancel₀ _ (nonzeroPow hx' m)] at h
  apply h.congr_of_eventuallyEq
  filter_upwards [monomialFactor_locally hx hf m] with t ht
  rw [ht]
  rfl

#print axioms secTan
#print axioms oddDirect
#print axioms oddReciprocal
#print axioms tanSine
#print axioms cotCosine
#print axioms cotSine
#print axioms tanCosine
#print axioms secPower
#print axioms secRatio
#print axioms sinSec
#print axioms cosCsc
#print axioms tanSec
#print axioms cotCsc
#print axioms cotEven
#print axioms quarticFactor
#print axioms monomial
end Issue21
