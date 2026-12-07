import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Regular real-parameter branches, principal complex powers. A residual
primitive is differentiated only at the substitution point. Scaling a complex
base along a positive ray preserves its argument, even on the negative axis. -/
noncomputable section
namespace PR17
open Filter Topology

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

def splitFactor (d m : ℂ) (j : ℤ) (x : ℝ) : ℂ :=
  d^j * (d*(x:ℂ))^(m-j) / (x:ℂ)^(m-j)

private lemma splitFactor_locally {x : ℝ} {d : ℂ} (hx : x ≠ 0) (hd : d ≠ 0)
    (m : ℂ) (j : ℤ) : ∀ᶠ y in 𝓝 x, splitFactor d m j y = splitFactor d m j x := by
  filter_upwards [sameRay hx] with y hr
  have scale (r : ℝ) (hrpos : 0 < r) : splitFactor d m j (r*x) = splitFactor d m j x := by
    have hx' := Complex.ofReal_ne_zero.mpr hx
    have hr' := Complex.ofReal_ne_zero.mpr hrpos.ne'
    unfold splitFactor
    rw [Complex.ofReal_mul, mul_left_comm d (r:ℂ) (x:ℂ),
      scalePow hrpos (mul_ne_zero hd hx'), scalePow hrpos hx']
    field_simp [nonzeroPow hr' (m-j), nonzeroPow hx' (m-j)]
  simpa only [div_mul_cancel₀ y hx] using scale (y/x) hr

private lemma weighted {x d : ℂ} (hx : x ≠ 0) (hd : d ≠ 0) (m : ℂ) (j : ℤ) :
    d^j * (d*x)^(m-j) / x^(m-j) * x^m = (d*x)^m := by
  have decomp (z : ℂ) (hz : z ≠ 0) : z^m = z^j * z^(m-j) := by
    conv_lhs => rw [show m = (j:ℂ)+(m-j) by ring, Complex.cpow_add _ _ hz, Complex.cpow_intCast]
  rw [decomp x hx, decomp (d*x) (mul_ne_zero hd hx), mul_zpow]
  field_simp [nonzeroPow hx (m-j)]

/-- 5.3.2 cells 21 and 22. F is the same ArcTan or ArcCot interpretation on
both sides. j may be IntPart(m), including truncation towards zero for m<0.
The bound integer p in the source is positive; the identity also covers p=0. -/
theorem inverseTrigFactor (F : ℂ → ℂ) {a b c d m n : ℂ} (j : ℤ) (p : ℕ)
    {x : ℝ} (hx : x ≠ 0) (hd : d ≠ 0) {P : ℝ → ℂ}
    (hP : HasDerivAt P ((x:ℂ)^m * (a + b*F (c*(x:ℂ)^n))^p) x) :
    HasDerivAt (fun t => splitFactor d m j t * P t)
      ((d*x)^m * (a + b*F (c*(x:ℂ)^n))^p) x := by
  have h := hP.const_mul (splitFactor d m j x)
  rw [← mul_assoc, splitFactor, weighted (Complex.ofReal_ne_zero.mpr hx) hd] at h
  apply h.congr_of_eventuallyEq
  filter_upwards [splitFactor_locally hx hd m j] with t ht
  rw [ht]
  rfl

/-- The factor extracted before the cosine substitution. -/
def sineFactor (c m : ℂ) (s : ℝ) : ℂ := (c*s)^m / ((s^2:ℝ):ℂ)^(m/2)

private lemma sineFactor_locally (c m : ℂ) (hc : c ≠ 0) {s : ℝ} (hs : s ≠ 0) :
    ∀ᶠ t in 𝓝 s, sineFactor c m t = sineFactor c m s := by
  have scale (r : ℝ) (hr : 0 < r) : sineFactor c m (r*s) = sineFactor c m s := by
    have hs' := Complex.ofReal_ne_zero.mpr hs
    have hs2 := Complex.ofReal_ne_zero.mpr (pow_ne_zero 2 hs)
    have hpow : ((r^2:ℝ):ℂ)^(m/2) = (r:ℂ)^m := by
      have h := Complex.cpow_mul_ofReal_nonneg hr.le 2 (m/2)
      rw [Real.rpow_two] at h
      convert h.symm using 2
      push_cast
      ring
    unfold sineFactor
    rw [mul_pow, Complex.ofReal_mul, Complex.ofReal_mul, mul_left_comm c (r:ℂ) (s:ℂ),
      scalePow hr (mul_ne_zero hc hs'), scalePow (sq_pos_of_pos hr) hs2, hpow]
    field_simp [nonzeroPow (Complex.ofReal_ne_zero.mpr hr.ne') m, nonzeroPow hs2 (m/2)]
  filter_upwards [sameRay hs] with t ht
  simpa only [div_mul_cancel₀ t hs] using scale (t/s) ht

private lemma sineValue (c m : ℂ) (k : ℤ) {s : ℝ} (hs : s ≠ 0) :
    sineFactor c m s * (s:ℂ) * ((s^2:ℝ):ℂ)^(m/2+k) = (c*s)^m * (s:ℂ)^(2*k+1) := by
  have hs' := Complex.ofReal_ne_zero.mpr hs
  have hs2 := Complex.ofReal_ne_zero.mpr (pow_ne_zero 2 hs)
  rw [Complex.cpow_add _ _ hs2, Complex.cpow_intCast, zpow_add₀ hs', zpow_one]
  rw [zpow_mul]
  unfold sineFactor
  push_cast
  field_simp [nonzeroPow (pow_ne_zero 2 hs') (m/2)]

def sineResidual (a b m p : ℂ) (ff : ℝ) (n : ℤ) (u : ℝ) : ℂ :=
  ((1-ff^2*u^2:ℝ):ℂ)^((m+n-1)/2) * (a+b-b*((ff^2*u^2:ℝ):ℂ))^p

/-- 4.1.7 cell 31. n=2k+1 expresses the source parity guard, including negative
odd n. The sine may have either sign; the outside factor is locally constant. -/
theorem sineSubstitution {P : ℝ → ℂ} {a b c m p : ℂ} {e f ff x : ℝ} (k : ℤ)
    (hc : c ≠ 0) (hf : f ≠ 0) (hff : ff ≠ 0) (hs : Real.sin (e+f*x) ≠ 0)
    (hP : HasDerivAt P (sineResidual a b m p ff (2*k+1) (Real.cos (e+f*x)/ff))
      (Real.cos (e+f*x)/ff)) :
    HasDerivAt (fun t => ((-ff/f:ℝ):ℂ) * sineFactor c m (Real.sin (e+f*t)) *
      P (Real.cos (e+f*t)/ff))
      ((c*(Real.sin (e+f*x):ℂ))^m * (Real.sin (e+f*x):ℂ)^(2*k+1) *
        (a+b*(Real.sin (e+f*x):ℂ)^2)^p) x := by
  let S := Real.sin (e+f*x)
  let C := Real.cos (e+f*x)
  have hcirc : 1-C^2 = S^2 := by linarith [Real.sin_sq_add_cos_sq (e+f*x)]
  have hscale : ff^2*(C/ff)^2 = C^2 := by field_simp
  have hbase : a+b-b*(C^2:ℝ) = a+b*(S:ℂ)^2 := by
    rw [← Complex.ofReal_pow, ← hcirc]; push_cast; ring
  have harg : (m+((2*k+1:ℤ):ℂ)-1)/2 = m/2+k := by push_cast; ring
  change HasDerivAt P (sineResidual a b m p ff (2*k+1) (C/ff)) (C/ff) at hP
  rw [sineResidual, hscale, hbase, hcirc, harg] at hP
  have hU : HasDerivAt (fun t => Real.cos (e+f*t)/ff) (-S*f/ff) x := by
    simpa [S, Function.comp_def] using
      (((Real.hasDerivAt_cos (e+f*x)).comp x (((hasDerivAt_id x).const_mul f).const_add e)).div_const ff)
  have h := (hP.scomp x hU).const_mul (((-ff/f:ℝ):ℂ) * sineFactor c m S)
  have hcoeff : (-ff/f)*(-S*f/ff) = S := by field_simp
  rw [Complex.real_smul] at h
  have hd : ((-ff/f:ℝ):ℂ)*sineFactor c m S *
      (((-S*f/ff:ℝ):ℂ)*(((S^2:ℝ):ℂ)^(m/2+k)*(a+b*(S:ℂ)^2)^p)) =
      (c*S)^m * (S:ℂ)^(2*k+1) * (a+b*(S:ℂ)^2)^p := by
    have rearr (A B D E F : ℂ) : A*B*(D*(E*F)) = (B*(A*D)*E)*F := by ring
    rw [rearr, ← Complex.ofReal_mul, hcoeff, sineValue c m k hs]
  rw [hd] at h
  apply h.congr_of_eventuallyEq
  have ht : ContinuousAt (fun t : ℝ => Real.sin (e+f*t)) x := by fun_prop
  filter_upwards [ht.eventually (sineFactor_locally c m hc hs)] with t hfactor
  simp only [Function.comp_apply, hfactor, S]

#print axioms inverseTrigFactor
#print axioms sineSubstitution
end PR17
