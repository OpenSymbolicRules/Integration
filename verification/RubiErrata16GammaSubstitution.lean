import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The real substitution underlying 8.6 #19 (release cell 22). Specialize
G to the upper incomplete gamma at a fixed order. The premise states exactly
what it means for P to be the primitive of the residual integrand at U(x). -/
open Filter Topology
namespace PR17

theorem logarithmic_substitution {G P : ℝ → ℝ} {a b c d n x : ℝ}
    (hc : 0 < c) (hx : 0 < x) (hn : n ≠ 0)
    (hP : HasDerivAt P (G (d * (a + b * Real.log (c * x ^ n)))) (Real.log (c * x ^ n))) :
    HasDerivAt (fun t => (1 / n) * P (Real.log (c * t ^ n)))
      (G (d * (a + b * Real.log (c * x ^ n))) / x) x := by
  have hU : HasDerivAt (fun t : ℝ => Real.log (c * t ^ n)) (n * x⁻¹) x := by
    apply (((Real.hasDerivAt_log hx.ne').const_mul n).const_add (Real.log c)).congr_of_eventuallyEq
    filter_upwards [lt_mem_nhds hx] with t ht
    rw [Real.log_mul hc.ne' (Real.rpow_pos_of_pos ht n).ne', Real.log_rpow ht]
  convert (hP.comp x hU).const_mul (1 / n) using 1
  · rfl
  · field_simp [hn, hx.ne']

#print axioms logarithmic_substitution
end PR17
