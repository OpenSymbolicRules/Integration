# Rubi 4.17.3.0 reference edition

Start with [the release manifest](../editions/rubi-4.17.3.0/rules/meta.json) for new OSR integration work. Its 198 files follow the loader of Albert D. Rich's final version, published posthumously on 18 December 2023. Enable elementary rules, disable step display, and preserve both the file and array order. The manifest contains **7,375 converted source entries**. A host must implement the predicates, optional patterns, variable binding and operational heads it uses. In particular, preserve the distribution and evaluation semantics of Rubi's `Star` even though its arithmetic result is a product. Source order alone also cannot reproduce every Wolfram downvalue priority. [Upstream release and paclet](https://github.com/RuleBasedIntegration/Rubi/releases/tag/4.17.3.0)

| Input or output | Identity and interpretation |
|---|---|
| Released engine | Git tag `4.17.3.0`, commit `f7fa0fd7bfacd326bc9e125473c5bad41cfad4e4`. Official paclet SHA-256 `7949302d5988865222516ed27e29128b0e82e65f266b1ef344bda9bd2e3a11c5`. |
| OSR conversion | [Coverage ledger](../editions/rubi-4.17.3.0/coverage.json) includes the source path, file digest, converted count and omitted blocks with reasons. Each entry is addressed by release-qualified file identity and source ordinal. Pin the Integration commit to identify both the converter and its output. |
| Errata for consumers | Read [release errata](../editions/rubi-4.17.3.0/errata.json) before enabling a rule. In addition to the eight unbound-symbol cases, the six substitution errors and the [twelve unused pattern variables](#unused-pattern-variables-issue-21) below, seven rules have source errors: 4.5.2.1 cell 48 rewrites a cosecant integral using a cosine residual, 8.1 cell 52, 8.2 cell 53, 8.4 cell 29 and 8.5 cell 29 drop the residual `Int` of a logarithmic substitution (8.4 and 8.5 also test `MemberQ[..., x]` instead of `F`), and 8.1 cell 69 and 3.3 cell 43 test `e f - d g` where the substitution needs `e g - d h`. Each record matches the file identity, local ID and payload digest and gives the corrected `replacement` payload with its own digest. Use the replacement in place of the shipped entry; if the digest differs, review the entry instead. Records with action `enable` add an omitted source rule with extra guards (9.1 cells 1 and 8 with `IGtQ[n, 0]`) at a free local ID, before the shipped rule `insert_before`. |
| OSR compatibility profile | The existing [7,418-entry manifest](../rules/meta.json) uses maintenance revision `61e9c18ea248061cd83c67882f7c91a73cef912d`. It has its own addresses and its own [errata records](rubi-errata.json). The earlier seven replacements have local IDs 4.5.2.1 #47, 8.1 #52 and #69, 8.2 #53, 8.4 #27, 8.5 #27 and 3.3 #33; the six of issue #16 have 5.3.2 #17 and #18, 4.3.9 #31 and #32, 8.6 #19 and 4.1.7 #51; the eleven of issue #21 are listed [below](#unused-pattern-variables-issue-21). Existing v1 proof references use this lineage. |
| Tests | The 72,254 distributed examples in `tests/` have separate provenance. The paclet does not package this corpus. OSR pins [MathematicaSyntaxTestSuite](https://github.com/RuleBasedIntegration/MathematicaSyntaxTestSuite/tree/32b79cedb8a5a80e82e6db9f67e9cdf88cf11217). The upstream [website TestFiles](https://github.com/RuleBasedIntegration/RuleBasedIntegration.github.io/tree/847499d12b0b5e66b6a50838eeea3e0f231aa69e/TestFiles) is another edition. Their expected steps and reference expressions can differ. |

At the OSR compatibility snapshot `8c22e67`, regenerating the independent fixture suite with the checked-in converter produces 72,478 entries. At that snapshot five distributed files differed. The [fixture conversion correction](fixture-fidelity.md) restores reproducibility at the same upstream pin. In particular, consumer campaigns should pin the JSON snapshot and the source edition before comparing step counts. [Converter drift run](https://github.com/OpenSymbolicRules/Integration/actions/runs/45549029660)

The loader, package metadata, utility file and all 198 loaded rule files agree byte for byte between the release Git tree and the paclet. The maintenance revision also declares 4.17.3.0. Eight subsequent commits changed upstream, including definite-integral checks and limit directions. A version string cannot distinguish the two. Do not add the two profile counts or transfer a proof by matching a bare ID. [Upstream revision comparison](https://github.com/RuleBasedIntegration/Rubi/compare/f7fa0fd7bfacd326bc9e125473c5bad41cfad4e4...61e9c18ea248061cd83c67882f7c91a73cef912d)

The pinned loader has 7,410 textual `Int` definitions. With step display disabled, it selects one of each of 22 pairs of alternatives. The release exports 7,375 rules. The 13 other selected integration definitions are transcribed in the [coverage ledger](../editions/rubi-4.17.3.0/coverage.json) with their original conditions, proposed order and divisor guards, and a link to the checked real interpretation. The remaining six non-rule blocks define five helper predicates and initialize the Gamma flag. See the [cell-by-cell review](derivative-cell-review.md). All 198 loaded files contain converted rules. Section 4.1.8 contains eight entries, including four repeated source definitions. Its substitutions use a fresh local factor on every invocation of `Module`. A consumer must preserve the local binding during recursive integration. Section 9.1 includes eight active source rules. Cells 2, 4 and 5 integrate weighted derivatives of positive integer order by parts. Cells 9 and 12 perform product and power-product substitutions. Cells 19–21 integrate first derivatives of products, quotients and logarithmic quotients. See the [function bindings and real-domain hypotheses](rubi-translation-proposal.md#real-proofs-for-the-three-first-derivative-rules). Coverage counts describe transcription. Rule applicability, mathematical validity and compiled Lean evidence must be evaluated independently. The release archive carries the [upstream MIT notice](../editions/rubi-4.17.3.0/LICENSE). See also [the source-profile and verification notes](source-edition.md).

## Unbound symbol in eight Rubi rules

John Verzani identified the same unassigned package symbol `u` in two different roles. Match the errata by revision, file identity, local rule ID and payload digest before applying a replacement. Both editions preserve their source cells and loader positions. [Integration issue 15](https://github.com/OpenSymbolicRules/Integration/issues/15)

| Section | Release cell | Maintenance rule ID | Replacement |
|---|---|---|---|
| 1.4.1 | 30 | 86 | Keep the final guard `ILtQ[p,0]`. An unassigned `u` independent of `x` is a constant polynomial in `x`. |
| 1.4.1 | 31–33 | 87–89 | Remove the final guard. Since `EqQ[u,1]` is false, its negated conjunction with `EqQ[p,1]` is true even for the bare sum with `p=1`. |
| 4.1.9 | 3, 4 | 3, 4 | Drop the free multiplier in the sine and cosine residual integrals. |
| 4.5.9 | 3, 4 | 3, 4 | Apply the same correction to secant and cosecant. |

The algebraic replacements preserve Rubi's dispatch with its private symbol unassigned. Binding the guard to the pattern variable `Fx` would change dispatch in both directions. For example, the first guard would admit a positive integer exponent with a nonpolynomial weight, and the other three would reject a bare sum with exponent one. The reported tests used Rubi's literal behavior. This decision applies only to these four guards.

The four trigonometric replacements retain the unweighted pattern. Write `t` for the trigonometric term raised to `n`. The source condition `b²=4ac` gives `(b+2ct)²=4c(a+bt+ct²)`. The extracted power ratio is locally constant on a regular domain with consistent branches and a nonzero divisor. An engine unable to establish those conditions should defer the rewrite. At `a=c=1, b=2, n=1, p=1/2` and positive trigonometric values, the extracted factor is exactly one half. Taking `u=3` makes the source residual give three times the input integrand. The corrected residual recovers the input throughout this interval. These are regression witnesses on a real domain. No Lean certificate is attached to these records.

## Six incorrect substitutions (issue 16)

John Verzani traced wrong SymJOSR answers on the RUBI test problems to six rules whose results do not differentiate back to their integrands. The maintenance revision `61e9c18` (lines 24–25, 28–29, 25 and 34 of the respective files) and the release `f7fa0fd` state them identically. Each record replaces the result and keeps the source pattern. The Gamma replacement also appends a nonzero guard. [Integration issue 16](https://github.com/OpenSymbolicRules/Integration/issues/16)

| Section | Release cell | Maintenance rule ID | Replacement |
|---|---|---|---|
| 5.3.2 | 21, 22 | 17, 18 | The residual integral keeps the pattern's `ArcTan[c x^n]` (resp. `ArcCot[c x^n]`); the source has `c x`. |
| 4.3.9 | 25, 26 | 31, 32 | Swap the prefactors: `-g/e` for the substitution `u = Cot[d + e x]/g` and `g/e` for `u = Tan[d + e x]/g`, and keep the reciprocal powers in the residual: `Subst[Int[(g x)^m (a + b (g x)^(-n) + c (g x)^(-2 n))^p/(1 + g^2 x^2), x], x, u]`. Where the inner tangent (resp. cotangent) is positive the source returns the negative of an antiderivative. |
| 8.6 | 22 | 19 | `1/n Subst[Int[Gamma[p, d (a + b x)], x], x, Log[c x^n]]` with the added guard `NeQ[n, 0]`; the source omits `Int`, as 8.1 cell 52 did (issue 12), and admits `n = 0`, where `1/n` is undefined but the integrand is finite. |
| 4.1.7 | 31 | 51 | `-ff/f (c Sin[e + f x])^m/(Sin[e + f x]^2)^(m/2) Subst[Int[(1 - ff^2 x^2)^((m + n - 1)/2) (a + b - b ff^2 x^2)^p, x], x, Cos[e + f x]/ff]`. Under `u = Cos[e + f x]/ff` the source's `(c ff u)^m` is `(c Cos[e + f x])^m`. |

The source's 4.3.9 residual `(g x)^(m - 2 n p) (c + b (g x)^n + a (g x)^(2 n))^p` pulls `(g x)^(-2 n p)` out of the p-th power. That is valid only where the substitution variable is positive or `2 n p` is an even integer: in the review of PR 17, `a = c = e = m = 1`, `b = -1`, `d = 0`, `n = 2`, `p = 1/4` at `x = -π/4` gives integrand −1 for both rules, while the sign-corrected source residual differentiates to +1. Since `n` is even, `(g u)^(-n)` and `(g u)^(-2 n)` are exactly the powers of the inner function, so the replacement distributes no fractional power. The test keeps this counterexample as a regression and also checks points with a negative inner function and non-integer `m` and `p`.

The 4.1.7 replacement follows the treatment of `(d Sin[e + f x])^m (a + b Sin[e + f x]^2)^p` in release cell 21 of the same section (maintenance rule 41). For odd `n`, `(Sin²)^((m + n - 1)/2) Sin = (Sin²)^(m/2) Sinⁿ`, and the extracted factor `(c Sin)^m/(Sin²)^(m/2)` is locally constant where `Sin[e + f x] ≠ 0`, with principal powers on either sign of the sine. `scripts/test_rubi_errata.py` evaluates both versions of each rule by the chain rule at explicit points, including points with negative sine and a negative `c` for 4.1.7: the replacements reproduce the integrand and the originals do not. The numerical tests exercise individual applications. The following Lean theorems establish identities on explicit domains.

### Lean verification of the six replacements

The [evidence index](../verification/RubiErrata16.json) binds the five declarations to the twelve reviewed replacement payloads, one per rule and edition. A regression test compares the SHA-256 of each live replacement against this index. The theorems represent an indefinite integral by a function whose derivative at the substitution point equals the residual integrand. The integration parameter is real throughout.

| Section and maintenance IDs | Lean declaration in namespace `PR17` | Domain proved |
|---|---|---|
| 4.3.9 #31, #32 | [cotSubstitution and tanSubstitution](../verification/RubiErrata16ReciprocalSubstitutions.lean) | Real slope `e ≠ 0`, real extracted factor `g ≠ 0`, and sine and cosine nonzero at the point. Both signs of the substitution coordinate are covered, with complex coefficients and principal complex powers. The reciprocal identities hold for every integer `n`, including all source-admissible even integers. |
| 5.3.2 #17, #18 | [inverseTrigFactor](../verification/RubiErrata16PowerSubstitutions.lean) | `x ≠ 0`, `d ≠ 0`, both signs of real `x`, principal complex powers. The proof works for the same function on both sides, so it specializes independently to ArcTan and ArcCot without assuming a derivative or a branch identity for either. Set `j = IntPart(m)` and the remainder is `m − j`. |
| 4.1.7 #51 | [sineSubstitution](../verification/RubiErrata16PowerSubstitutions.lean) | `f ≠ 0`, real `ff ≠ 0`, `c ≠ 0`, and nonzero sine of either sign. The theorem uses `n = 2k + 1` for any integer `k` and locally constant extraction with principal complex powers. |
| 8.6 #19 | [logarithmic_substitution](../verification/RubiErrata16GammaSubstitution.lean) | `x > 0`, `c > 0`, `n ≠ 0`, and a primitive of the residual integrand. Specialize the real-valued function to upper incomplete gamma at a fixed real order on its real domain. |

**Application boundaries.** The nonzero slope is necessary for the displayed coefficients. For 4.3.9 take `d = π/4, e = 0, a = c = m = p = 1, b = −1, n = 2, n2 = 4`. Both source integrands equal 1 and satisfy the guards; the replacement asks for division by zero. For 4.1.7 take `e = π/4, f = 0, a = b = c = m = n = p = 1`. The integrand equals 3/4 and the coefficient divides by zero. These examples concern the serialized rules; an engine may simplify constant angles before matching. Consumers must establish the denominator and branch conditions before applying a replacement. The 8.6 replacement explicitly guards its scalar divisor `n`.

The substitutions use the value of `FreeFactors` as a nonzero constant independent of the integration variable. Hosts must check this property for their implementation. Holomorphic differentiation with a complex independent variable and the behavior of a CAS matcher are outside these theorems. The issue-16 errata and their scoped proofs are separate from the generated v1 proof catalogue.

## Unary sign guard for the hyperbolic cosine integral (issue 18)

In both editions, section 4.1.10 rule 5 calls `NegQ[c*f*fz/d, 0]`. Rubi defines only `NegQ[u_]`. In a clean Rubi session the binary call stays unevaluated, so the guard cannot authorize the rule. Consumers reproducing the raw source reach rule 6 when its conditions hold. Consumers applying the digest-matched erratum delete the trailing zero, leaving rule 5 in place immediately before rule 6. The predicate tests the fixed coefficient independently of the integration variable. [Issue 18](https://github.com/OpenSymbolicRules/Integration/issues/18) · [Rubi's predicate definition](https://github.com/RuleBasedIntegration/Rubi/blob/61e9c18ea248061cd83c67882f7c91a73cef912d/Rubi/IntegrationUtilityFunctions.m#L642-L643)

For example, set `d=f=fz=1`, `c=−2` and `e=π/2−2i`. The repaired guard selects the reflected argument of Chi, which equals 2 at `x=0`. Taking `c=2` and `e=π/2+2i` instead selects rule 6. On numerical real coefficients, `NegQ` is strict negativity. In general consumers need the upstream notion of negative form, which can inspect symbolic and complex expressions.

The [Lean theorem](../verification/RubiErrata18.lean) checks both affine substitutions on regular complex branches. It assumes a local function with derivative `cosh(z)/z` at the selected argument, the source phase equality and nonzero divisors. With `K=f*fz` and `z=c*K/d+K*x`, the phase equality gives `sin(e+i*K*x)=cosh(z)`. Differentiating `Chi(±z)/d` then recovers the input. The sign of `c*K/d` chooses a representation; the argument can still cross a singularity or branch cut as `x` varies. The theorem supplies a local derivative identity. It makes no global claim about an additive branch constant.

## Unused pattern variables (issue 21)

John Verzani reported that the source rule 4.1.0.2 for `(a Sec)^m (b Tan)^n` binds `b` without testing it or returning it, which explains 22 of the 26 wrong answers of a SymJOSR run over 7,870 problems. The report also lists rules of 4.1.9 and 8.1 with the same defect; 8.1 was corrected with issue 12. A scan of both editions for pattern variables that occur only in the pattern, or only in the pattern and `FreeQ`, found the other rules below. [Integration issue 21](https://github.com/OpenSymbolicRules/Integration/issues/21)

| Section | Release cell | Maintenance rule ID | Replacement |
|---|---|---|---|
| 4.1.0.2 | 18 | 16 | Add `b` to `FreeQ` and multiply the result by `b^n`. Since `n` is an odd integer, `(b Tan)^n = b^n Tan^n`. |
| 4.1.9 | 25, 26, 35, 36 | 43, 44, 47, 48 | Add `EqQ[n2, 2*n]`, which the other rules of the section state. |
| 1.2.2.1 | 5 | — | Add `EqQ[n2, 2*n]` and list `n` in `FreeQ`, as cells 4 and 6 do. |
| 4.5.9 | 7, 8 | 19, 20 | `(c + b (f x)^n + a (f x)^(2 n))^p/(f x)^(2 n p)` in the residual. The source has `(b + a (f x)^n)^p/(f x)^(n p)`, which drops `c`. |
| 4.5.9 | 17, 18 | 23, 24 | The last coefficient of the residual trinomial is `a`; the source repeats `c`. |
| 4.5.9 | 18, 20 | 24, 26 | The pattern has `csc` in both terms; the source writes `sec` in the last one. |
| 1.4.1 | 63 | 107 | The extracted factor is `(f x)^m/x^m`; the source writes `(c x)^m/x^m` with `c` from the denominator `c + d x^n`. |

With `b = 1` the 4.1.0.2 replacement returns the source result. In Rubi a constant factor usually leaves the integral before this rule applies, so the defect shows mainly in hosts whose matcher binds `b` to the remaining factors of a product. For `Sec[x] Tan[x]/(Sec[x]^2 + 1)` such a host chose `b = 1/(Sec[x]^2 + 1)` and returned `Sec[x]`; the new `FreeQ` rejects this binding. For negative `n` the parameter `b` must be nonzero, as in the integrand.

Two further powers are corrected in the same records. In 4.1.9 release cells 35 and 36 the factor `g` takes the power `1 - m` instead of `m + 1`, and in 4.5.9 release cells 17 and 18 the power of `f` uses `2 n p` instead of `n p`. Rubi's `FreeFactors` returns 1 for `Sin[d + e x]` and `Cos[d + e x]`, so these powers have no effect there. With the corrected powers the replacements hold for any nonzero constant factor.

The replacements of 4.5.9 release cells 18 and 20 are the only ones that change a pattern. A consumer that patches results and conditions alone must also replace the pattern of these entries.

The scan also reported rules that need no change: 1.4.1 #103 (release cell 56), where `b c = a d` makes the quotient constant for every `n`; 4.7.5 #3–#5 (release cells 61–63), where a Pythagorean identity removes the angle; and 9.1 #2 (release 1.1.1.1 cell 3), where `b = 0` removes `x^n`. The unloaded legacy file 1.3.4 "Normalizing algebraic functions" contains an older copy of 1.4.1 #107 as rule 11. The manifest excludes that file, so it has no erratum.

`scripts/test_rubi_errata.py` evaluates every original and replacement by the chain rule at explicit points. Each replacement reproduces its integrand, and each original fails on an input that its own conditions accept. These are numerical witnesses on real points. The slope `e` (`f` in 4.1.0.2) must be nonzero, which the source conditions do not state.

### Lean verification of the issue-21 replacements

The [evidence index](../verification/RubiErrata21.json) binds twelve declarations of [RubiErrata21.lean](../verification/RubiErrata21.lean) to the 23 replacement payloads, one per rule and edition. A regression test compares the SHA-256 of each live replacement against this index. As for issue 16, a theorem represents the residual integral by a function `P` whose derivative at the substitution point is the residual integrand, and shows that the replacement differentiates to the integrand. The integration parameter is real, the coefficients are complex and the axioms are `propext`, `Classical.choice` and `Quot.sound`.

| Section and maintenance IDs | Lean declaration in namespace `Issue21` | Domain proved |
|---|---|---|
| 4.1.0.2 #16 | `secTan` | `n = 2k + 1` for any integer `k`, `a ≠ 0`, `f ≠ 0`, sine and cosine nonzero at the point, principal complex power `m`. |
| 4.1.9 #43, #44, #47, #48 | `tanSine`, `cotCosine`, `cotSine`, `tanCosine` (from `oddDirect` and `oddReciprocal`) | `m = 2k + 1`, `e ≠ 0`, `g ≠ 0`, cosine (resp. sine) nonzero, and both nonzero for #47 and #48. The trinomial is an arbitrary function `W` of the substituted function, so `n` and `p` are any complex numbers once `n2 = 2 n` identifies the pattern's trinomial with `W`. |
| 4.5.9 #19, #20, #23, #24 | `sinSec`, `cosCsc`, `tanSec`, `cotCsc` (from `secPower` and `secRatio`) | `m = 2k + 1`, integers `n` and `p`, `e ≠ 0`, `f ≠ 0`, sine and cosine nonzero. |
| 4.5.9 #26 | `cotEven` | `m = 2j`, `n = 2l`, any complex `p`, `e ≠ 0`, `f ≠ 0`, sine nonzero. The residual writes `x^m/(1 + f^2 x^2)` before the power; `ExpandToSum` is the identity. |
| 1.2.2.1 (release cell 5) | `quarticFactor` | Pointwise identity of the two integrands at any complex `y = x^n`, with `b^2 = 4 a c`, `2 c d = b e`, `q = 2j + 1`, `c ≠ 0`, `e ≠ 0` and a nonzero trinomial. Integer powers stand for `e^(q-1)` and `c^((q-1)/2)`. |
| 1.4.1 #107 | `monomial` | `x ≠ 0` of either sign, `f ≠ 0`, principal complex power `m`; the extracted factor is locally constant. |

The constants `g` and `f` that `Module` binds with `FreeFactors` are 1 in Rubi; the theorems hold for every nonzero real value, which covers the corrected powers of `g` and `f`. The theorems do not cover the original rules, whose failures the numerical witnesses show, nor a CAS matcher's choice of bindings.

## Reproduce the released edition

Use the repository's converter environment. The output directory must be new. The producer reads Git objects directly and works with any Rubi checkout containing the pinned commit. Pass the optional downloaded paclet to verify the archive digest and all 201 source blobs.

```sh
git submodule update --init vendor/Rubi
julia --project=converter -e 'using Pkg; Pkg.instantiate()'
python3 scripts/rubi_release.py vendor/Rubi /tmp/osr-rubi-release --paclet /path/to/Rubi-4.17.3.0.paclet
python3 scripts/check_expanded_profile.py /tmp/osr-rubi-release/rules editions/rubi-4.17.3.0/rules
cmp /tmp/osr-rubi-release/coverage.json editions/rubi-4.17.3.0/coverage.json
cmp /tmp/osr-rubi-release/errata.json editions/rubi-4.17.3.0/errata.json
cmp /tmp/osr-rubi-release/LICENSE editions/rubi-4.17.3.0/LICENSE
```

See [post-release CAS rules and regression cases](post-rubi.md) for additions with independent provenance.
