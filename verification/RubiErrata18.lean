import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Regular complex branches of the two Chi substitutions in Rubi 4.1.10.
K denotes f*fz. A local Chi branch has derivative cosh(z)/z at its argument.
The sign guard chooses between the branches; it is unnecessary in the
chain-rule calculation. -/
namespace Rubi.Errata18

theorem coshIntegral_substitution {Chi : ℂ → ℂ} {c d e K x s : ℂ}
    (hs : s = 1 ∨ s = -1) (hd : d ≠ 0) (hK : K ≠ 0) (hx : c+d*x ≠ 0)
    (he : d*(e-(Real.pi:ℂ)/2) - c*K*Complex.I = 0)
    (hChi : HasDerivAt Chi
      (Complex.cosh (s*(c*K/d + K*x)) / (s*(c*K/d + K*x))) (s*(c*K/d + K*x))) :
    HasDerivAt (fun t => Chi (s*(c*K/d + K*t))/d)
      (Complex.sin (e+K*Complex.I*x)/(c+d*x)) x := by
  let z := c*K/d + K*x
  have he' : e+K*Complex.I*x = z*Complex.I+(Real.pi:ℂ)/2 := by
    dsimp [z]
    field_simp [hd] at he ⊢
    linear_combination he
  have hsine : Complex.sin (e+K*Complex.I*x) = Complex.cosh z := by
    rw [he', Complex.sin_add_pi_div_two, Complex.cos_mul_I]
  have hscale : z*d = K*(c+d*x) := by dsimp [z]; field_simp
  have hz : z ≠ 0 := fun h => mul_ne_zero hK hx (by simpa [h] using hscale.symm)
  have hU := ((((hasDerivAt_id x).const_mul K).const_add (c*K/d)).const_mul s)
  have h := (hChi.comp x hU).div_const d
  change HasDerivAt (fun t => Chi (s*(c*K/d + K*t))/d)
    ((Complex.cosh (s*z)/(s*z))*(s*(K*1))/d) x at h
  convert h using 1
  rw [hsine]
  rcases hs with rfl | rfl <;> simp only [one_mul, neg_one_mul, Complex.cosh_neg, mul_one] <;>
    field_simp [hd, hx, hz] <;> linear_combination (Complex.cosh z)*hscale

#print axioms coshIntegral_substitution
end Rubi.Errata18
