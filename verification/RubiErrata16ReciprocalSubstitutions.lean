import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
import Mathlib.Analysis.SpecialFunctions.Pow.Complex
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Integration PR 17, 18579a1, 4.3.9 (maintenance 31/32, release 25/26).
The integration parameter is real and the values may be complex. The same
principal-power weight occurs on both sides, with its polynomial intact. -/
noncomputable section
namespace PR17

def trigWeight (a b c m p : ℂ) (q r s : ℝ) : ℂ :=
  (q : ℂ) ^ m * (a + b * (r : ℂ) + c * (s : ℂ)) ^ p

def trigResidual (a b c m p : ℂ) (g : ℝ) (n : ℤ) (u : ℝ) : ℂ :=
  (1 / (1 + g^2 * u^2) : ℝ) •
    trigWeight a b c m p (g*u) ((g*u)^(-n)) ((g*u)^(-(2*n)))

private lemma reciprocalSubst {P : ℝ → ℂ} {Q : ℝ → ℝ} {a b c m p : ℂ} {k g x : ℝ}
    (n : ℤ) (hk : k ≠ 0) (hg : g ≠ 0)
    (hQ : HasDerivAt Q (k*(1+(Q x)^2)) x)
    (hP : HasDerivAt P (trigResidual a b c m p g n (Q x/g)) (Q x/g)) :
    HasDerivAt (fun t => (g/k) • P (Q t/g))
      (trigWeight a b c m p (Q x) ((Q x)⁻¹ ^ n) ((Q x)⁻¹ ^ (2*n))) x := by
  have h := (hP.scomp x (hQ.div_const g)).const_smul (g/k)
  change HasDerivAt (fun t => (g/k) • P (Q t/g)) _ x at h
  unfold trigResidual at h
  have hmul : g * (Q x/g) = Q x := by field_simp
  have hsq : g^2 * (Q x/g)^2 = (Q x)^2 := by rw [← mul_pow, hmul]
  rw [hmul, hsq, smul_smul, smul_smul] at h
  have hc : g/k * (k*(1+(Q x)^2)/g) * (1/(1+(Q x)^2)) = 1 := by
    have hpos : 1 + (Q x)^2 ≠ 0 := by positivity
    field_simp
  simpa only [hc, one_smul, inv_zpow, zpow_neg] using h

private lemma cotInv (t : ℝ) : Real.cot t = (Real.tan t)⁻¹ := by
  simp [Real.cot_eq_cos_div_sin, Real.tan_eq_sin_div_cos]

private lemma tanSlope (d e x : ℝ) (hc : Real.cos (d+e*x) ≠ 0) :
    HasDerivAt (fun t => Real.tan (d+e*t)) (e*(1+Real.tan (d+e*x)^2)) x := by
  have h := (Real.hasDerivAt_tan hc).comp x (((hasDerivAt_id x).const_mul e).const_add d)
  rw [← Real.inv_one_add_tan_sq hc] at h
  simpa [Function.comp_def, mul_comm, one_div] using h

theorem tanSubstitution {P : ℝ → ℂ} {a b c m p : ℂ} {d e g x : ℝ} (n : ℤ)
    (he : e ≠ 0) (hg : g ≠ 0) (hc : Real.cos (d+e*x) ≠ 0)
    (_hs : Real.sin (d+e*x) ≠ 0)
    (hP : HasDerivAt P (trigResidual a b c m p g n (Real.tan (d+e*x)/g))
      (Real.tan (d+e*x)/g)) :
    HasDerivAt (fun t => (g/e) • P (Real.tan (d+e*t)/g))
      (trigWeight a b c m p (Real.tan (d+e*x)) (Real.cot (d+e*x)^n)
        (Real.cot (d+e*x)^(2*n))) x := by
  simpa only [cotInv] using reciprocalSubst n he hg (tanSlope d e x hc) hP

theorem cotSubstitution {P : ℝ → ℂ} {a b c m p : ℂ} {d e g x : ℝ} (n : ℤ)
    (he : e ≠ 0) (hg : g ≠ 0) (hc : Real.cos (d+e*x) ≠ 0)
    (hs : Real.sin (d+e*x) ≠ 0)
    (hP : HasDerivAt P (trigResidual a b c m p g n (Real.cot (d+e*x)/g))
      (Real.cot (d+e*x)/g)) :
    HasDerivAt (fun t => (-g/e) • P (Real.cot (d+e*t)/g))
      (trigWeight a b c m p (Real.cot (d+e*x)) (Real.tan (d+e*x)^n)
        (Real.tan (d+e*x)^(2*n))) x := by
  have hq : Real.tan (d+e*x) ≠ 0 := by rw [Real.tan_eq_sin_div_cos]; exact div_ne_zero hs hc
  have hd : HasDerivAt (fun t => Real.cot (d+e*t)) ((-e)*(1+Real.cot (d+e*x)^2)) x := by
    have h := (tanSlope d e x hc).inv hq
    have hval : -(e*(1+Real.tan (d+e*x)^2))/Real.tan (d+e*x)^2 =
        (-e)*(1+Real.cot (d+e*x)^2) := by rw [cotInv]; field_simp; ring
    rw [← hval]
    rw [show (fun t => Real.cot (d+e*t)) = (fun t => Real.tan (d+e*t))⁻¹ from
      funext (fun t => cotInv (d+e*t))]
    exact h
  simpa only [div_neg, neg_div, cotInv, inv_inv] using
    reciprocalSubst n (neg_ne_zero.mpr he) hg hd hP

#print axioms tanSubstitution
#print axioms cotSubstitution
end PR17
