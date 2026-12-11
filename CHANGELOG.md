# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed
- The faithfulness check reports corrected variants (Specification
  V1-R-005g: a `corrected:` finding, derived provenance, a proof, the source
  pattern and conditions as prefix) separately instead of as different rules.
- Validate release-addressed v1 entries against the pinned RUBI 4.17.3.0 cell
  fingerprints and report their faithfulness separately in mixed catalogues.
- Project the literal RUBI atom `Pi` to the OpenMath constant `nums1#pi`
  when checking v1 fidelity.
- Replace the vertical-axis angle supplement with the project-authored
  axis-angle supplement (`supplements/axis-angle`, MIT): two rules for a
  general slope, ∫ Atan2(0, a x + b) dx = π|a x + b|/(2a) and
  ∫ x Atan2(0, a x² + b) dx = π|a x² + b|/(4a) with a ≠ 0, new Lean proofs
  (`OSR.AxisAngle.affine`, `OSR.AxisAngle.quadratic`), new examples and
  documentation (`docs/axis-angle.md`). The
  `maxima-lean` recipe is now `axis-angle-lean`.

### Removed
- Remove the logarithm and real-minimum regression vectors and their
  importer, which were taken from GPL-licensed test suites, together with
  the GPL license files that accompanied them. No file of this repository
  is distributed under a GPL license any more.

### Added
- Prove the 23 issue-21 replacements in Lean (`verification/RubiErrata21.lean`, twelve declarations): each replacement differentiates to its integrand on an explicit real domain with complex coefficients. `verification/RubiErrata21.json` binds the declarations to the replacement digests, and a regression test checks the binding.
- Correct Rubi rules with unused pattern variables through replacement errata, eleven in the compatibility profile and twelve in the 4.17.3.0 release (issue #21): `b` in 4.1.0.2 #16, the missing `EqQ[n2, 2*n]` of 4.1.9 #43, #44, #47, #48 and of release 1.2.2.1 cell 5, the coefficients and mixed `csc`/`sec` patterns of 4.5.9 #19, #20, #23, #24 and #26, and the factor `(f x)^m/x^m` of 1.4.1 #107. Two replacements per edition change the pattern. The shipped rule files keep the source text; numerical witnesses check each original and replacement.
- Publish v1 artifacts from Verification report `71e6ba97…`: `arcsin`,
  `arccos` and `arcsinh` interpreted over ℂ and 127 more rules refuted over ℂ
  (1,821 complex counterexamples; 7 rules unsupported over ℂ).
- Publish v1 artifacts from Verification report `208c1ca4…` (Lean
  `47b4089`): `coth` and `arctanh` interpreted over ℂ and 177 more rules
  refuted over ℂ (1,694 complex counterexamples; 11 rules unsupported over ℂ).
- Publish v1 artifacts from Verification report `6fcec279…` (Lean
  `372a9ea`): 15 more rules with order conditions proved over ℂ (760 in all).
- Publish v1 artifacts from Verification report `c60fda5d…` (Lean
  `684df41`): order conditions (`relation1#gt`, `relation1#geq`) are
  interpreted over ℂ between real values (provisional mapping), and 872
  rules are refuted over ℂ by transporting their real counterexamples
  (1,517 complex counterexamples in all; 46 rules remain unsupported over ℂ).
- Record the unary sign guard for Rubi 4.1.10 rule 5 in both editions, with branch-selection regressions and a local derivative theorem for the two Chi substitutions (issue #18).
- Add hash-linked Lean evidence and domain qualifications for all six issue-16 replacements in both Rubi editions.
- Correct six Rubi rules through replacement errata in both lineages (issue #16): the lost exponent of `ArcTan[c x^n]` and `ArcCot[c x^n]` in 5.3.2 #17 and #18, the swapped substitution signs of 4.3.9 #31 and #32 (whose residual now keeps the reciprocal powers inside the fractional power), the missing residual `Int` of 8.6 #19 (with an added `NeQ[n, 0]` guard), and the cosine power that replaces `(c Sin[e + f x])^m` in 4.1.7 #51. The shipped rule files keep the source text; numerical witnesses check each original and replacement.
- Record edition-specific errata for eight Rubi rules with an unbound `u` (issue #15). Four replacements preserve algebraic guard behavior and four correct trigonometric residual integrals.

- Record six RUBI 4.17.3.0 source cells with real counterexamples and five guard-strengthened variants with real proofs. The quarter-turn sine variant is also certified over the complex numbers.
- Synchronize v1 with Verification report `66b6307e…` for Lean `38a01a7`.
  The catalogue gains 34 original RUBI 4.17.3.0 cells and five guarded
  variants. Of the 39 new entries, 18 carry explicit empty-domain findings
  on the real carrier. Exports include 4,088 entries.
- Publish v1 artifacts from Verification report `af53f705…`: 10 more rules
  proved over ℂ with the principal square root (4049 rules, 1761 proved over
  ℝ, 742 over ℂ).
- Publish v1 artifacts from Verification report `1340fb73…`: 6 more rules
  proved over ℂ with the principal square root (4049 rules, 1761 proved over
  ℝ, 732 over ℂ).
- Publish v1 artifacts from Verification report `d3321b5c…`: `arith1#root`
  (index 2) is interpreted over ℂ as the principal square root off its branch
  cut (provisional mapping for 380 more rules), and 15 rules are proved over ℂ
  (4049 rules, 1761 proved over ℝ, 726 over ℂ).
- Publish v1 artifacts from Verification report `2927d53f…`: `sec`, `csc`,
  `sech` and `csch` are interpreted over ℂ as in the CMP (reviewed mapping
  for 123 more rules), 4.5.2.1 #11 and #12 are proved over ℂ, and 8 rules
  move from unsupported to unproved over ℂ (4049 rules, 1761 proved over ℝ,
  711 over ℂ).
- Publish v1 artifacts from Verification report `d6b812c5…`: 14 corrected
  variants of refuted rules (restated residuals for 5.1.4 and 7.1.4/7.2.4, a
  closed form for 4.7.9 #79, sign corrections for the release rules 7.3.7 #20
  and #22), proved over ℝ (4049 rules, 1761 proved over ℝ, 709 over ℂ).
- Publish v1 artifacts from Verification report `f96b2f1c…`: 16 descendants
  of strengthened variants refuted over ℂ, proved over ℂ and ℝ (4035 rules,
  1747 proved over ℝ, 708 over ℂ).
- Publish v1 artifacts from Verification report `ec090d5e…`: 56 more rules of
  the RUBI 4.17.3.0 release, refuted over ℝ by a second witness search (4019
  rules, 1731 proved and 2288 refuted over ℝ, 692 proved over ℂ).
- Publish v1 artifacts from Verification report `6efc87a7…`: 412 more rules
  of the RUBI 4.17.3.0 release, refuted over ℝ by definedness witnesses found
  mechanically (3963 rules, 1731 proved and 2232 refuted over ℝ, 692 proved
  over ℂ).
- Publish v1 artifacts from Verification report `1b11519a…`: 35 more rules of
  the RUBI 4.17.3.0 release (25 source rules, 9 proved over ℝ, 4 of them
  vacuously, and 16 refuted, and 10 strengthened variants; 3551 rules, 1731
  proved over ℝ, 692 over ℂ).
- Publish v1 artifacts from Verification report `8d4454a5…`: 157 more rules
  of the RUBI 4.17.3.0 release (111 source rules, 56 proved over ℝ and 55
  refuted, and 46 strengthened variants; 3516 rules, 1712 proved over ℝ, 689
  over ℂ).
- Publish v1 artifacts from Verification report `acb38ebe…`: 161 more rules
  of the RUBI 4.17.3.0 release (105 source rules, 46 proved over ℝ and 59
  refuted, and 56 strengthened variants; 3359 rules, 1610 proved over ℝ, 659
  over ℂ).
- Publish v1 artifacts from Verification report `c2ef2c9e…`: 147 rules of
  the RUBI 4.17.3.0 release absent from the v0.1 corpus (122 source rules,
  94 proved over ℝ and 28 refuted, and 25 strengthened variants), and the
  last two v0.1 rules unproved over ℝ are settled (3198 rules, 1508 proved
  over ℝ, 641 over ℂ).
- Publish v1 artifacts from Verification report `9ee8869f…`: the rules still
  unproved over ℝ with a reviewed mapping are settled (61 proofs over ℝ, 15
  of them vacuous, 4 over ℂ, counterexamples for the others) and 15 more
  strengthened variants are proved (3051 rules, 1388 proved over ℝ, 604
  over ℂ).
- Publish v1 artifacts from Verification report `bd418408…`: seven
  strengthened variants false as distributed are corrected and proved; 24
  proofs and 252 counterexamples are added to existing rules (RUBI 4.1.12
  #83, #84, 1.1.4.1 #11, 4.5.1.2 #80 and 4.1.2.2 #3 are refuted over ℝ);
  21 new strengthened variants are proved (3036 rules, 1314 proved over ℝ,
  595 over ℂ).
- Publish v1 artifacts from Verification report `6f3951f8…`: 169 more
  strengthened variants are proved with hand-written proofs, 16 of them over ℂ
  as well (1265 rules proved over ℝ, 584 over ℂ).
- Publish v1 artifacts from Verification report `91657130…`: 74 more
  strengthened variants are proved with hand-written proofs, 12 of them over ℂ
  as well (1096 rules proved over ℝ, 568 over ℂ).
- Publish v1 artifacts from Verification report `8d7669a9…`: 26 more
  strengthened variants are proved and 12 rules gain a complex proof (1022
  rules proved over ℝ, 555 over ℂ).
- Publish v1 artifacts from Verification report `f138cc51…`: 5 more
  strengthened variants are proved, 3 of them over ℂ as well (996 rules proved
  over ℝ, 538 over ℂ).
- Publish v1 artifacts from Verification report `c620aee5…`: 1.3.3 #28 is
  proved over ℝ (991 rules proved over ℝ, 535 over ℂ).
- Publish v1 artifacts from Verification report `5c245184…`: 3 more
  strengthened variants are proved over ℝ (990 rules proved over ℝ, 535 over
  ℂ).
- Publish v1 artifacts from Verification report `bb3e4c5e…`: 8 more
  strengthened variants are proved over ℝ (987 rules proved over ℝ, 535 over
  ℂ).
- Publish v1 artifacts from Verification report `648d6ff6…`: 28 more
  strengthened variants are proved, 17 of them over ℂ as well (979 rules
  proved over ℝ, 535 over ℂ).
- Publish v1 artifacts from Verification report `903118da…`: 3 more
  strengthened variants are proved (951 rules proved over ℝ, 518 over ℂ).
- Publish v1 artifacts from Verification report `1bcce0d9…`: 4 more
  strengthened variants are proved (948 rules proved over ℝ, 515 over ℂ).
- Publish v1 artifacts from Verification report `5aff832a…`: 12 more
  strengthened variants are proved (944 rules proved over ℝ, 511 over ℂ).
- Publish v1 artifacts from Verification report `8e46f427…`: 6 more
  strengthened variants are proved (932 rules proved over ℝ, 501 over ℂ).
- Publish v1 artifacts from Verification report `252eac00…`: 16 more
  strengthened variants are proved (926 rules proved over ℝ, 497 over ℂ).
- Publish v1 artifacts from Verification report `1cef1f55…`: 14 more
  strengthened variants are proved (910 rules proved over ℝ, 484 over ℂ).
- Publish v1 artifacts from Verification report `b88763ad…`: 28 more
  strengthened variants are proved (896 rules proved over ℝ, 474 over ℂ).
- Publish v1 artifacts from Verification report `4ae2417a…`: 16 more
  strengthened variants are proved (868 rules proved over ℝ, 455 over ℂ).
- Publish v1 artifacts from Verification report `24225826…`: 19 more
  strengthened variants are proved (852 rules proved over ℝ, 445 over ℂ).
- Publish v1 artifacts from Verification report `eca1a388…`: 42 more
  strengthened variants are proved (833 rules proved over ℝ, 428 over ℂ).
- Publish v1 artifacts from Verification report `d421c735…`: 26 more
  strengthened variants are proved (791 rules proved over ℝ, 404 over ℂ).
- Publish v1 artifacts from Verification report `1bab263c…`: 29 more
  strengthened variants are proved (765 rules proved over ℝ, 380 over ℂ).
- Publish v1 artifacts from Verification report `9ec04d58…`: 36 more
  strengthened variants are proved (736 rules proved over ℝ, 360 over ℂ).
- Publish v1 artifacts from Verification report `b16db6c6…`: 9 more
  strengthened variants are proved (700 rules proved over ℝ, 348 over ℂ).
- Publish v1 artifacts from Verification report `868bd0e4…`: 29 more
  strengthened variants are proved (691 rules proved over ℝ, 340 over ℂ).
- Publish v1 artifacts from Verification report `76460993…`: 24 more
  strengthened variants are proved (662 rules proved over ℝ, 321 over ℂ).
- Publish v1 artifacts from Verification report `542a5fcb…`: 11 more
  strengthened variants are proved (638 rules proved over ℝ).
- Publish v1 artifacts from Verification report `b56b4d49…`: 25 more
  strengthened variants are proved (627 rules proved over ℝ).
- Publish v1 artifacts from Verification report `53e0cee4…`: 34 more
  strengthened variants are proved (602 rules proved over ℝ).
- Publish v1 artifacts from Verification report `131b26d2…`: 10 more
  strengthened variants are proved (568 rules proved over ℝ).
- Publish v1 artifacts from Verification report `5f00452c…`: 6 more
  strengthened variants are proved (558 rules proved over ℝ).
- Publish v1 artifacts from Verification report `8eb8f276…` (`arith1#abs`
  registered; this rule set is unchanged).
- Publish v1 artifacts from Verification report `f5ecf169…`: 2 more
  strengthened variants are proved (552 rules proved over ℝ).
- Publish v1 artifacts from Verification report `bf4bc858…`: 12 more
  strengthened variants are proved (550 rules proved over ℝ).
- Enable Rubi 9.1 cells 1 and 8 (integral of a derivative and substitution
  v = f^(n-1)(x)) with the guard `IGtQ[n, 0]` through `enable` errata records
  in both lineages (issue #13), with numerical witnesses and the Lean real
  interpretations recorded in the coverage ledger.
- Publish v1 artifacts from Verification report `a8c03095…`: 14 more
  strengthened variants are proved (538 rules proved over ℝ).
- Publish v1 artifacts from Verification report `1b7f8b15…`: 36 more
  strengthened variants are proved (524 rules proved over ℝ, 306 over ℂ).
- Correct seven Rubi rules through replacement errata in both lineages
  (`docs/rubi-errata.json`, `editions/rubi-4.17.3.0/errata.json`): the missing
  residual `Int` in 8.1 #52, 8.2 #53, 8.4 #27 and 8.5 #27 (issue #12), the
  `MemberQ[..., x]` conditions of 8.4 #27 and 8.5 #27, the proportionality
  condition of 8.1 #69 and 3.3 #33, and the cosecant residual of 4.5.2.1 #47
  (issue #11), formerly a skip record. The shipped rule files keep the source
  text; numerical witnesses check each original and replacement.
- Load Rubi derivative substitutions 9 and 12 with their original guards. Preserve all thirteen other source transcriptions, separate restrictions and checked real interpretations in the release coverage ledger.
- Check real interpretations of all fifteen remaining Rubi 9.1 cells in Lean, including power substitutions, negative-order recurrences for a coherent primitive pair, and a zero-slope counterexample.
- Check the published fixture index against the converter input hashes in the local test suite. Refresh the three source hashes changed by the scoped-rule recovery.
- Recover 118 integration rules in the Rubi 4.17.3.0 release and 207 entries in the compatibility profile. Preserve lexical locals, source order and published IDs across all 198 loaded files. Restore the upper denominator bound in compatibility rule 1.2.1.1 #13 and both scoped general quadratic cases reported in issue #10.
- Record a zero-denominator witness for three omitted substitution rules in Rubi 4.17.3.0 section 9.1. Check the original guards and input expressions and prove the coefficient obstruction in Lean.
- Link the six recovered section 9.1 rules to their exact real Lean statements and hypotheses. The citations are attached by upstream file digest and source cell.
- Verify the real sine, cosine and positive-base exponential derivative recurrences in Lean for every positive integer order and every primitive of the residual integrand, with explicit regularity and branch hypotheses.
- Recover three integration-by-parts recurrences with positive integer derivative order in Rubi 4.17.3.0 section 9.1. Preserve the order-zero case, residual integral, coefficient and source guards. The reference edition now contains 7,255 entries.
- Recover Rubi 4.17.3.0 section 9.1 cells 19–21 in the release JSON using explicit unary function applications and their original guards.
- Prove the real product, quotient and logarithmic quotient primitives from Rubi 4.17.3.0 section 9.1 cells 19–21 and document their differentiability, denominator and branch hypotheses.
- Prove both real Maxima vertical-axis angle primitives in Lean and show that the linear primitive has no derivative at the origin. Link the rules to their checked theorems and replay them with the published verification pins.
- Add two real vertical-axis angle integration rules derived from Maxima, two one-step examples and four branch-aware logarithm regressions with reproducible source locations.
- Publish 12 reproducible integer-order integration benchmarks from SymbolicIntegration.jl, covering Bessel J, Y, I, K and both Hankel functions with positive-real assumptions and source locators.
- Add an optional positive-real moment supplement for Bessel J, Bessel Y and first-kind Hankel, with six oriented rules and nine one-, two- and three-step examples.
- Publish per-case source locations and file hashes for the Rubi fixture suite, including 872 cases with extra reference fields and all 49 version-dependent step expressions.
- Provide a reproducible reference edition of Rubi 4.17.3.0 with 7,249 converted entries, release-qualified identities, coverage and a fingerprinted exclusion for section 4.5.2.1 cell 48.
- Add four independently sourced Airy integration rules, six one-step examples and seven regression problems from SymPy and the SageMath Giac backend with reference primitives and derivative checks.
- Import the 3,001-entry Lean export, including 118 additional original default-profile rules and the previously audited RUBI 2.3 #1.
- Restore 1,704 RUBI entries in source order, increasing the default manifest to 7,208 while retaining previous rule IDs, conditions and provenance.
- Recover all 30 previously empty loaded RUBI sections with upstream text and source order. Include 68 converted rules from 11 sections in the default profile.
- Reconcile the default v0.1 inventory with v1 proof records by provenance ID,
  distinguishing original translations from strengthened and generalized
  variants, with optional per-entry theorem evidence.

### Fixed

- Reject the unmapped RUBI constant `ImaginaryI` during source-faithfulness checks and report its source address. The regenerated catalogue retains all three affected cells in the migration report.
- Specify the supported real domain of the two-coordinate OpenMath interpretation and document the 19 Rubi fixtures with explicitly imaginary coordinates.
- Reject a unary/binary arctangent mismatch when checking the fidelity of a v1 translation against a v0.1 source file.
- Distinguish unary arctangent from the two-coordinate angle in both Rubi profiles, the Maxima supplement and 69 benchmark cases. Declare the horizontal-first `Atan2` extension and regenerate the fixture fingerprints.
- Publish the 72,254 active Rubi integration tests. Reserve the IDs of 331 tuples formerly read from Wolfram comments, recover Gamma case 233 with postfix factorial, and correct 17 conditional step counts.
- Reproduce all 72,584 recognized Rubi test tuples at the pinned fixture revision. Recover 61 formal derivative examples while preserving all previously published case IDs. Encode the function, order and held substitutions explicitly and emit large integer literals exactly.
- Check fixture drift against a fresh output tree and stop batch publication when a tuple cannot be converted.
- Publish a fingerprinted exclusion for RUBI 4.5.2.1 #47 with its Lean witness.
- Preserve both endpoints of the RUBI order predicates in v1. Recheck the
  affected statements and bring 39 additional original identities into v1.
- Recover the last step-display conditional in the pinned RUBI loader (4.7.5 #72). Compare all 22 plain branches against the distributed rules and document the upstream cosecant counterexample.
- Reject oversized integers during conversion instead of silently rounding
  exact values through floating point in the JSON output.
- Preserve the reviewed source load order when updating manifest counts and
  reject missing or duplicate entries instead of silently sorting all files.
- Run the non-executable validation script through Bash from the justfile.
- Recover 29 multiline normalization rules in section 1.4.2, retaining
  source identities and explicitly recording 26 exact legacy duplicates.
- Correct the root RUBI source version to `4.17.3.0` as declared by the
  pinned source; historical per-rule `4.16.1` labels remain under audit.
- Reject unsupported compound function heads instead of silently converting
  them to an invented `UnknownHead` operator.
- Parse notebook-generated RUBI `::Code::` cells as multiline expressions;
  report unsupported syntax and avoid replacing a batch on conversion
  warnings. Source versions for new conversions are read from `PacletInfo.m`
  rather than hard-coded. Existing corpus provenance is not silently relabelled.

- `scripts/v1_faithfulness.py` reads a trig head missing from a file's
  semantics (whose inert form is listed as `osr#sin`, …) as its `transc1`
  symbol; the `Subst` rules of 4.3.9 raised a `KeyError` before.
- Report `5ea2f5e8…`: the nine rules migrated in `37faa87a…` declared
  exponent metavariables independent of x without an `independence:`
  finding, so `scripts/check-v1.sh` failed on the v1 files distributed with
  that report; the findings are added and the check passes.

### Changed
- Update the Verification report reference to `be5858f` for the v1 export.
- Update the Verification report reference to `8dde015` for the v1 export.
- Replace the section-sorted default load manifest with the pinned RUBI source
  file sequence; 23 files absent from that sequence remain on disk but are not
  loaded by default. Thirty loaded files are still empty.
- Update the Specification submodule to the reviewed lexical-binding and
  RUBI `Star` contract; no Mathlib or RUBI pin is changed.
- Prepare candidate `Star` and lexical `With` semantic declarations while
  retaining the fail-closed export guard until the specification and consumer
  capability contract are adopted.
- `scripts/v1_faithfulness.py` reads `Subst[Int[H, x], x, g]` as the residual
  integral evaluated at `g`, `int(λx. H)(g)` (V1-E-002b). The current v1
  files are unaffected.
- `scripts/v1_faithfulness.py` puts compound v0.1 conditions in conjunctive
  normal form (`cnf`): `And` flattens, `Or` distributes over `And`, `Not`
  moves inward (De Morgan; the negation of a comparison is the opposite
  comparison), so an `Or` whose disjuncts are conjunctions or negations
  becomes several `logic1#or` conditions. The current v1 files are
  unaffected.
- `scripts/v1_faithfulness.py` reads `GeQ[a, b]` and `Not[LtQ[a, b]]` as
  `geq(a, b)`, `LeQ[a, b]` and `Not[GtQ[a, b]]` as `geq(b, a)`
  (`relation1#geq`), and `Or[c, d, …]` as a left-nested `logic1#or`, the
  condition forms added to OSR v1. The current v1 files are unaffected.
- `scripts/v1_faithfulness.py` reads `Acot[u]` as `arctan(u^-1)` (Mathematica
  defines `ArcCot[z]` so); the fragment has no `transc1#arccot`. The current
  v1 files are unaffected.
- `scripts/v1_faithfulness.py` reads `Acoth[u]` as `arctanh(u^-1)` (the same
  value over ℝ and on the principal complex branch); the fragment has no
  `transc1#arccoth`. The current v1 files are unaffected.
- `scripts/v1_faithfulness.py` reads RUBI's inert trig functions `sin`,
  `cos`, `tan`, `cot`, `sec` and `csc` as `Sin`, `Cos`, `Tan`, `Cot`, `Sec`
  and `Csc` (same value). The current v1 files are unaffected.
- `scripts/v1_faithfulness.py` reads `Simp[e]` and `Simp[e, x]` as `e` (RUBI's algebraic
  normaliser does not change the value), flattens `And[…]` conditions and
  reads `Not[EqQ[a, b]]` as `NeQ[a, b]` and `Not[NeQ[a, b]]` as `EqQ[a, b]`.
  This lets more rules be migrated faithfully; the current v1 files are
  unaffected.
- `scripts/v1_faithfulness.py` reads a power `E^u` of the constant `E` as the
  exponential `exp(u)` (`transc1#exp`), the way the v0.1 corpus writes
  exponentials; a bare `E` is unchanged. This lets rules written with `E^u`
  be migrated faithfully; the current v1 files are unaffected.

### Added
- Compare loader order across RUBI revisions.
- Audit pinned RUBI source coverage and recover notebook cells for review.
- Update the v1 integration export to 2,882 rules: RUBI 1.1.1.2 #21 is
  proved over ℝ and RUBI 7.3.7 #19 has a Lean-checked real counterexample.
- Update the v1 integration export to 2,880 rules, including RUBI 5.3.7 #19
  with its original condition and a Lean-checked real counterexample.
- Report per-rule `Star` and `With` syntax requirements in experimental
  recovery output, without implying complete consumer capability analysis.
- Reject legacy fabricated `UnknownHead` applications in default loaded rules;
  report their presence in excluded legacy files.
- Preserve postfix prime notation in the parser AST without exporting it;
  the pinned derivative-rule file can now be parsed for further analysis.
- Preserve compound function heads in the internal parser AST for analysis;
  conversion still explicitly rejects them pending a reviewed OSR mapping.
- Add a read-only audit of local declarations and assignments in blocked
  `Module` expressions, explicitly reporting parser failures and limitations.
- Add an isolated experimental recovery command and per-file failure report
  for currently loaded empty RUBI sections, without modifying the corpus.
- Add an explicit, fail-closed selector for isolated analysis of RUBI's
  conditional show-steps rule branches; this does not enable rule export.
- Add a reproducible read-only audit of the pinned RUBI source file load order.
- Document the conditional sum-by-term integration cell in RUBI section 1.4.1
  and why its loading branches need separate treatment.
- An explicitly opt-in, isolated conversion mode for auditing candidate
  `Star` and `With` expressions; production batch conversion remains guarded.
- A read-only, machine-readable audit of parsed notebook cells and remaining
  unsupported constructs; it makes no verification claim about candidates.
- A reviewable proposal for translating `Star`, local bindings and upstream
  file order without inventing execution equivalence.
- Distribute report `ded3200b…`: strengthened RUBI substitution rule 3.1.2
  #7 is proved and certified over ℝ and ℂ.
- Distribute report `16fbcf98…`: strengthened RUBI rule 3.1.2 #2 is refuted
  over ℂ at the logarithm branch cut; its real proof is retained.
- Distribute report `57aac641…`: strengthened RUBI rule 3.1.2 #2 is proved
  over ℝ; its complex case remains unproved.
- Distribute report `4e6b4e27…`, including the independently proved order-free
  generalization of RUBI 1.1.3.4 #16, certified over ℝ and ℂ.
- Distribute report `4da74784…`, including the independently proved order-free
  generalization of RUBI 1.1.3.4 #27, certified over ℝ and ℂ.
- Distribute report `8ab03171…`, including the independently proved order-free
  generalization of RUBI 1.1.3.4 #29, certified over ℝ and ℂ.
- Distribute report `45bd9d80…`, including an independently proved order-free
  generalization of RUBI 1.1.3.4 #28, certified over ℝ and ℂ.
- The faithfulness check recognizes separately reported, independently proved
  generalized derived rules, while still checking patterns and replacements.
- Distribute report `69091961…`, with recursive rules 1.1.3.4 #28 and #29
  proved over ℝ and ℂ; 817 rules remain unproved over ℝ.
- Distribute report `545316d7…`, with recursive rule 1.1.3.4 #27 proved
  over ℝ and ℂ; 819 rules remain unproved over ℝ.
- Distribute report `5443a884…`, with recursive rule 1.1.3.4 #16 proved
  over ℝ and ℂ; 820 rules remain unproved over ℝ.
- Distribute report `36b2732a…`, with rule 1.1.3.4 #15 proved over ℝ and ℂ;
  821 rules remain unproved over ℝ.
- Distribute report `c707d4e1…`, with recursive rule 1.1.1.3 #19 proved
  over ℝ and ℂ; 822 rules remain unproved over ℝ.
- Distribute report `45f886b8…`: 2875 rules, including four newly proved
  strengthened variants; 823 remain unproved over ℝ.
- Report `091039ab…`: 279 more RUBI rules are reported as not migrated (320 in
  all: fractional exponents or powers `F^(…)` with a non-constant exponent),
  and 7.2.5 #17 is migrated and refuted; 1075 rules.
- Report `cea7b8c1…`: 40 more RUBI rules are migrated and refuted, found by a
  wider definedness search; 1074 rules.
- Report `292461d9…`: three more RUBI rules are migrated and refuted (3.2.3 #9,
  3.4 #1, 3.5 #1); 1034 rules.
- Report `c183135e…`: nine more RUBI rules are migrated and refuted at
  degenerate coefficients (1.1.1.4, 1.1.1.7, 1.1.3.3, 1.1.3.4, 1.2.2.3, 4.7.9,
  7.3.4); 1031 rules.
- Report `a882d460…`: five more RUBI rules are migrated, two proved (1.3.3 #24,
  6.7.9 #76) and three refuted (1.3.3 #36, 1.2.1.5 #17, 1.2.1.6 #26); 1022
  rules.
- Report `2c80798e…`: ten more RUBI rules are migrated and refuted at a single
  point (1.2.2.8 #1, #2, 1.3.3 #6, 1.2.2.3 #47, #48, #51, #52, 1.2.2.4 #71,
  #72, 3.1.2 #12); 1017 rules.
- Report `41cc6232…`: six more RUBI rules are migrated, five proved by parts
  (6.1.12 #27, #28, 4.1.12 #41, #42, 3.3 #9) and one refuted (5.3.5 #7); 1007
  rules.
- Report `eea66e08…`: four more RUBI rules are migrated, three refuted (5.3.4
  #144, 6.3.12 #3, #4) and one proved (1.2.2.3 #25); 1001 rules.
- Report `0caffa06…`: eight more RUBI rules are migrated, five proved (7.3.1
  #1, 7.3.4 #41, 7.3.7 #41, 6.7.9 #73, #75) and three refuted over ℝ and ℂ
  (4.7.6 #4, #5, 6.7.6 #4); 997 rules.
- Report `e79b3e32…`: 21 more RUBI rules are migrated, 19 proved and two
  refuted over ℝ (6.7.9 #86 to #89, 4.7.9 #94 to #97, 6.7.7, 4.7.7 and 6.7.8);
  989 rules.
- Report `0c1101a8…`: 48 more RUBI rules are migrated and proved over ℝ, eight
  of them over ℂ too (7.2.3, 7.2.4, 6.7.9, 6.1.11, 7.3.4, 7.3.1, 4.7.9, 4.7.6,
  6.7.6, 7.3.7, 5.3.7, 6.7.7, 5.1.1, 5.1.2, 7.1.1, 7.1.2, 7.2.1 and 7.2.2); 968
  rules.
- Report `d285fa25…`: six RUBI splits with a shifted exponent (7.3.4 #5,
  #95, 7.3.1 #25, #115, 5.3.4 #5, #95) are migrated and proved over ℝ; 920
  rules.
- Report `7f700cf4…`: eight more RUBI linear splits (7.3.x and 6.1.12) are
  migrated and proved over ℝ; 914 rules.
- Report `bba020e2…`: 7.3.4 #39 and 7.3.1 #59 are migrated and proved over
  ℝ; 906 rules.
- Report `cf523cae…`: six more RUBI rules (7.3.4 #89, #91, 7.3.1 #109,
  #111, 5.3.4 #89, #91) are migrated and proved over ℝ; 904 rules.
- Report `d9ebd02b…`: five more RUBI rules (5.3.7 #13, #43, #45, 7.3.4 #13,
  7.3.7 #13) are migrated and proved over ℝ; 898 rules.
- Report `ff17058b…`: ten more RUBI rules (arctanh and arctan families) are
  migrated and proved over ℝ by integration by parts; 893 rules.
- Report `b4b80ded…`: 19 more RUBI rules not considered before are migrated
  and refuted over ℝ; 883 rules.
- Report `8dc11a68…`: 14 more RUBI rules not considered before (5.3.4,
  7.3.1, 7.3.4 and 6.7.7) are migrated and proved, 4 of them also over ℂ;
  864 rules.
- Report `574f2788…`: 247 RUBI rules not considered before, including
  reciprocal, hyperbolic, inverse and square-root rules, are migrated and
  refuted (all over ℝ, 53 over ℂ); 850 rules.
- Report `37faa87a…`: nine RUBI rules not considered before (1.2.1.2 #93–95,
  1.2.3.3 #41, #42, #47 and 1.2.3.4 #92, #93, #100) are migrated and proved
  over ℝ and ℂ as RUBI states them; 603 rules.
- Report `be992810…`: seven more strengthened variants (1.3.1 #4, 1.3.2 #1
  and 2.3 #11, #23, #24, #26 and #35, the latter with `F > 0`) are proved over
  ℝ and ℂ; 594 rules.
- Report `59e5b849…`: six strengthened variants with a tighter exponent bound
  or more nonzero conditions (1.2.2.4 #59–62, 1.1.1.3 #53 and 3.4 #7) are
  proved, five over ℝ and ℂ and one over ℝ only; 587 rules.
- Report `3bcfa359…`: eight strengthened variants whose candidates had
  failed the numerical truth check at a single zero are proved with that zero
  excluded, one over ℝ and ℂ and seven over ℝ only; 581 rules.
- Reports `83ab90fe…` and `be9100af…`: 23 strengthened variants whose
  candidates had been sampled too rarely (an `EqQ` condition) are sampled
  again with the equalities solved and proved, 19 over ℝ and ℂ and four over
  ℝ only; 573 rules.
- Report `2f2be88e…`: eight strengthened variants refuted by the pole probe
  are corrected with one more nonzero exponent and proved (1.1.3.3 #18 over ℝ
  and ℂ; 3.2.1 #2 and #13, 3.2.3 #2, #4 and #7, 3.3 #7 and 3.5 #23 over ℝ
  only); 550 rules.
- Report `76ee6db2…`: strengthened variants of nineteen refuted named rules
  (1.1.1.3 #8, 4.1.13 #3, …) are added, proved over ℝ and ℂ (thirteen) or over
  ℝ only (six); 542 rules.
- Reports `63a96db2…` to `f4757237…`: the last 19 strengthened variants
  distributed unproved are proved (118 over ℝ and ℂ, 24 over ℝ only); the
  variant of 3.3 #22 now also appends `n ≠ 0`, as it was false at `n = 0`.
- Reports `00a94414…` to `82672d5c…`: six more strengthened variants are
  proved over ℝ only (15 in all); 19 remain distributed unproved with a
  numerical check.
- Reports `7ef66d2f…` to `aa90538a…`: six more logarithmic strengthened
  variants are proved over ℝ only (nine in all); 25 remain distributed
  unproved with a numerical check.
- Reports `2b296f3e…` to `ca7e9f18…`: five more strengthened variants are
  proved (108 in all) and three logarithmic ones over ℝ only; 31 remain
  distributed unproved with a numerical check.
- Reports `6430a1e2…` to `43563e7c…`: 28 more strengthened variants are
  proved (103 in all), among them the first trigonometric and logarithmic
  ones; 39 remain distributed unproved with a numerical check.
- Reports `90265091…` to `65fee808…`: eleven more strengthened variants are
  proved (75 in all); 67 remain distributed unproved with a numerical check.
- Reports `dbf6b787…` to `5af3c5a6…`: nine more strengthened variants are
  proved (64 in all); 78 remain distributed unproved with a numerical check.
- Reports `0f686088…` to `a818d70c…`: the v1 set has 523 rules; 142 are
  strengthened variants of refuted rules, 55 of them proved and 87 distributed
  unproved with a numerical check (`numerical:` findings). 381 transcriptions
  are faithful to v0.1.
- Reports `75895afd…` to `37b59f6e…`: the v1 set has 408 rules; strengthened
  variants of 1.2.3.5 #2, 1.2.1.3 #13, #14, #24 and #25, 1.1.1.7 #6 and 1.1.1.3
  #9 are proved and certified over ℝ and ℂ. 381 transcriptions are faithful to
  v0.1 and 27 strengthened.
- Reports `5b1bc665…` and `86e9259d…`: the v1 set has 401 rules; strengthened
  variants of 1.1.1.3 #2, 1.2.1.1 #3, 1.2.1.2 #55, 4.1.12 #81 and #82, 1.2.1.4
  #65 and #66 are proved and certified over ℝ and ℂ. 381 transcriptions are
  faithful to v0.1 and 20 strengthened.
- Report `4a53a417…`: the v1 set has 394 rules; strengthened variants of
  1.2.1.2 #4, 1.2.1.3 #1 and 1.2.1.4 #1 are proved and certified over ℝ and ℂ.
  381 transcriptions are faithful to v0.1 and 13 strengthened.
- Report `5eeda009…`: the v1 set has 391 rules; strengthened variants of
  1.1.3.3 #10 and 1.1.3.4 #14 are proved and certified over ℝ and ℂ. 381
  transcriptions are faithful to v0.1 and 10 strengthened.
- Report `5df371f5…`: the v1 set has 389 rules; four more strengthened
  variants (1.1.1.2 #1, 1.1.3.2 #3, 1.1.3.1 #3 and 1.1.3.2 #6) are proved and
  certified over ℝ and ℂ. 381 transcriptions are faithful to v0.1 and 8
  strengthened.
- Report `13c7663e…`: the v1 set has 385 rules; four strengthened variants
  (1.1.1.1 #4, 9.1 #9, 4.1.13 #11 and #12 with a non-degeneracy condition) are
  proved and certified over ℝ and ℂ. 381 transcriptions are faithful to v0.1
  and 4 strengthened.
- `scripts/v1_faithfulness.py` accepts strengthened rules (Specification
  V1-R-005e): conditions appended after the converted v0.1 conditions, declared
  by a `strengthened:` finding, are counted separately.
- Reports `cbcbcb7e…` and `c508b1ac…`: the v1 set has 381 rules; 1.1.3.5 #42,
  1.1.3.6 #30 and 1.2.3.3 #56, #57 are proved and certified over ℝ and ℂ. All
  381 transcriptions are faithful to v0.1.
- Reports `fdee9c1b…` and `93cdf533…`: the v1 set has 377 rules; 1.1.3.5 #41 and
  1.1.3.6 #29 are proved and certified over ℝ and ℂ. All 377 transcriptions
  are faithful to v0.1.
- Reports `b2ee9abf…` and `99ef8103…`: the v1 set has 375 rules; 1.2.3.1 #1 and
  1.1.3.4 #45 are proved over ℝ and ℂ. All 375 transcriptions are faithful to
  v0.1.
- Reports `f8703dd9…`, `6f5b2f4d…` and `e85967a3…`: the v1 set has 373 rules; 12
  more refuted from random sampling, 1.2.4.1 #1 and 1.2.4.2 #1 proved, and 27
  half-integer rules reported as not migrated. All 373 transcriptions are
  faithful to v0.1.
- Report `aba1d4f5…`: the v1 set has 359 rules; 39 more RUBI rules from a wider
  inventory pass are refuted (38 in both domains). All 359 transcriptions are
  faithful to v0.1.
- Reports `4e719fca…`, `e0a3499e…` and `9caf6485…`: thirteen rules with `log`
  refuted over ℂ at the branch cut of the principal logarithm; no statement
  is left unproved in either domain (53 proved and 267 refuted over ℂ).
- Report `f3212525…`: eight one-domain refutations carried to the other
  domain (3.1.5 #33 over ℝ; 3.4 #9, 4.7.6 #2, 1.2.2.2 #19, 3.5 #14, #17,
  #22, #23 over ℂ); 61 proved and 259 refuted over ℝ, none unproved.
- Report `1255db02…`: the v1 set has 320 rules; 1.1.3.2 #69 (by parts) is
  proved over ℝ and ℂ (61 proved, 258 refuted and one unproved over ℝ). All
  320 transcriptions are faithful to v0.1.
- Report `65b5cda4…`: the v1 set has 319 rules; 3.3 #15 and 1.2.1.2 #101
  are proved over ℝ and ℂ, 1.2.1.2 #103 is refuted at `m = p = -1` (60
  proved, 258 refuted and one unproved over ℝ). All 319 transcriptions are
  faithful to v0.1.
- Report `fbfcffe6…`: the v1 set has 316 rules; 3.1.2 #8 and 4.7.9 #80 are
  proved over ℝ and ℂ (58 proved, 257 refuted and one unproved over ℝ). All
  316 transcriptions are faithful to v0.1.
- Report `322b4cca…`: the v1 set has 314 rules; 4.7.7 #34 and #35 are
  proved over ℝ and ℂ, 1.2.1.2 #54 and #59 refuted at `d = b = 0` (56
  proved, 257 refuted and one unproved over ℝ). All 314 transcriptions are
  faithful to v0.1.
- Report `d5681743…`: the v1 set has 310 rules; 4.7.9 #9, #10 and 4.7.7
  #26, #27 are proved over ℝ and ℂ, and 4.7.7 #32 is refuted at `x = π`
  (54 proved, 255 refuted and one unproved over ℝ). All 310 transcriptions
  are faithful to v0.1.
- Report `621dc8cf…`: the v1 set has 305 rules; 4.7.9 #78 and #82 are
  refuted over ℝ and ℂ at `x = π` (50 proved, 254 refuted and one unproved
  over ℝ). All 305 transcriptions are faithful to v0.1.
- Report `b96dae79…`: the v1 set has 303 rules; seven rewritings into a
  residual integral (1.1.1.2 #2, 1.1.1.3 #50, 3.1.4 #1, 3.1.5 #2, 3.3 #21,
  1.1.3.7 #11, #18) are proved over ℝ and ℂ (50 proved, 252 refuted and one
  unproved over ℝ). All 303 transcriptions are faithful to v0.1.
- Report `22741da9…`: the v1 set has 296 rules; 1.1.3.2 #68 (by parts) is
  proved over ℝ and ℂ (43 proved, 252 refuted and one unproved over ℝ). All
  296 transcriptions are faithful to v0.1.
- Report `c6220e09…`: the v1 set has 295 rules; 1.1.1.2 #4 is proved over ℝ
  and ℂ, 3.2.1 #7 and 4.7.8 #47, #48 are refuted (42 proved, 252 refuted and
  one unproved over ℝ). All 295 transcriptions are faithful to v0.1.
- Report `0a089a2f…`: the v1 set has 291 rules; 108 rules with `EqQ`
  conditions (`relation1#eq`) are refuted over ℝ, 102 also over ℂ (41
  proved, 249 refuted and one unproved over ℝ). All 291 transcriptions are
  faithful to v0.1.
- `scripts/v1_faithfulness.py` maps `EqQ[a, b]` to the OSR v1 condition
  `relation1#eq(a, b)` (Specification V1-R-005).
- Report `5bddaed2…`: the v1 set has 183 rules; the quartic reduction
  1.2.2.1 #4 is proved over ℝ and ℂ (41 proved, 141 refuted and one unproved
  over ℝ). All 183 transcriptions are faithful to v0.1.
- Report `65358b60…`: the v1 set has 182 rules; 1.2.2.2 #19 is refuted over
  ℝ and 3.1.4 #11 over ℝ and ℂ (40 proved, 141 refuted and one unproved
  over ℝ). All 182 transcriptions are faithful to v0.1.
- Report `64f0e4b1…`: the v1 set has 180 rules; the quadratic reductions
  1.2.1.1 #7 and 1.2.1.2 #11 are proved over ℝ and ℂ (40 proved, 139
  refuted and one unproved over ℝ). All 180 transcriptions are faithful to v0.1.
- Report `a956c4cc…`: the v1 set has 178 rules; 4.1.12 #53 and #54 are
  refuted over ℝ and ℂ (their results divide by `b`, which the conditions
  allow to vanish). All 178 transcriptions are faithful to v0.1.
- Report `029e916d…`: the v1 set has 176 rules; 4.1.12 #47 and #48 are
  proved over ℝ and ℂ (38 proved, 137 refuted and one unproved over ℝ).
  All 176 transcriptions are faithful to v0.1.
- Report `d53ec774…`: the v1 set has 174 rules; 4.7.8 #3 and #4 are
  proved over ℝ and 3.1.4 #16 over ℝ and ℂ (36 proved, 137 refuted and
  one unproved over ℝ). All 174 transcriptions are faithful to v0.1.
- Report `0a34c711…`: the v1 set has 171 rules. Two logarithmic rules
  (3.1.3 #8, 3.1.5 #24) are proved over ℝ and unproved over ℂ; 33 proved,
  137 refuted and one unproved over ℝ. All 171 transcriptions are faithful
  to v0.1.
- Report `9705f0ef…`: the v1 set has 169 rules. Four backlog rules
  (3.1.5 #15; 4.1.12 #35, #36; 4.7.9 #71) are proved over ℝ and ℂ; 31
  proved, 137 refuted and one unproved over ℝ. All 169 transcriptions are
  faithful to v0.1.
- Report `29465fa3…`: the v1 set has 165 rules. Nine more (1.2.2.1 #5;
  2.3 #23, #26, #35; 3.1.1 #3; 3.1.4 #9, #17; 3.1.5 #16; 3.3 #12) are
  refuted over ℝ and ℂ; 27 proved, 137 refuted and one unproved over ℝ.
  All 165 transcriptions are faithful to v0.1.
- Report `577cca61…`: the v1 set has 156 rules. Five binomial rules
  (1.1.3.1 #5; 4.1.11 #7, #8, #19, #20) are proved over ℝ and ℂ and 28
  more are refuted in both domains; 27 proved, 128 refuted and one
  unproved over ℝ. All 156 transcriptions are faithful to v0.1.
- Five further RUBI 4.16.1 rules refuted over ℝ and ℂ: 1.2.2.4 #57 and #58,
  2.1 #10, and 4.1.12 #45 and #46. Report `a8eff8f4…` brings the v1 set to 123 rules, with
  22 proved, 100 refuted and one unproved over ℝ; the original conditions
  are preserved and checked against the v0.1 corpus.
- `scripts/v1_faithfulness.py`, with tests: every v1 rule is compared with the
  OpenMath objects its v0.1 rule converts to under the documented conventions;
  `check-v1.sh` and CI run it.
- `docs/known-issues.md` §4: `E`, `ImaginaryI` and `Pi` are converted as free
  names without semantics (630 rules); the inventory now reports atoms a
  pattern does not bind (`rules_by_unbound_atom`) and excludes their rules.
- 105 RUBI rules with residual integrals in `v1/`, from Verification reports
  `4efb181a…`, `aca727e3…`, `a6036490…`, `5c32f229…` and `dfde2079…`: their results contain `int(λx. H)(x)` (Specification
  V1-E-002b) and hold for every choice of antiderivatives of the residual
  integrands; seventeen are proved and 88 refuted (most refutations proposed by a numerical search and proved in Lean). The `Specification`
  submodule advances to `791742d`.
- The inventory maps `NeQ`, `GtQ`, `LtQ`, `IntegerQ`, `IntegersQ`, `IGtQ` and
  `ILtQ` to the conditions of the fragment and reports the candidates with
  such conditions (twenty in all); `v1/` gains the seven migrated rules with
  `NeQ` conditions, from Verification report `be6f672a…`.
- OSR v1 files in `v1/` (`integration.osr.json` and its reports), generated
  by `OpenSymbolicRules/Lean` and published by Verification report
  `68dfb6f0…`: of the nine `FreeQ`-only rules with registered heads, two are
  proved, four are refuted by Lean counterexamples and three are not
  migrated.  `scripts/check-v1.sh` and a CI job check them.
- `scripts/inventory_v1.py`, a deterministic syntactic inventory of the
  migration candidates, with tests.
- A `justfile` with the `check`, `validate`, `test`, `v1`, `update-v1` and
  `inventory` entry points.

### Changed
- The converter maps the reciprocal, hyperbolic and inverse functions to
  their OpenMath `transc1` symbols (`Cot`, `Sec`, `Csc`, `Sinh` … `Csch`,
  `Asin` … `Acsc`, `Asinh` … `Acsch`) and `Abs` to `arith1#abs`, instead of
  `osr#<head>`; the 113 rule files that use them are regenerated (only their
  `semantics` blocks change).
- `scripts/v1_faithfulness.py` reads `Sqrt[a]` as `root(a, 2)`, and
  `scripts/inventory_v1.py` counts `EqQ` as an expressible condition.
- The new unit tests of `scripts/test_inventory_v1.py` and
  `scripts/test_v1_faithfulness.py` are defined before `unittest.main()`, so
  they run.
- `scripts/validate.sh` validates the rule and test files with parallel
  `check-jsonschema` processes (`OSR_CHECK_JOBS`, default: all cores): the
  validation takes under three minutes instead of about twenty.
- Refresh the generated OSR v1 files from Lean source digest `dcad68f4…`
  (the calculus rewriter decides closed conditions; this rule set is
  unchanged).
- The `Specification` submodule advances to `a1e5dfb`, which adds the v1
  schemas.
- `.gitignore` admits `justfile` and `v1/`.
- `docs/known-issues.md`, recording defects of the conversion with the
  measurement that found them.

### Fixed
- The converter now derives a rule file's `semantics` block from its
  constraints as well as its patterns and results. A constraint applies its
  predicates to mathematical expressions, so utility heads such as `Coeff`,
  `Expon`, `Denominator`, `Simplify`, and `PolynomialRemainder` were left
  undeclared in 37 of the 188 rule files and rejected by a host loader.
- The converter no longer declares an OpenMath symbol for a structural head of
  the expression language (`List`) or for a wildcard in operator position
  (`F_`, `G_`, `H_`); neither denotes a mathematical operation.

  Every one of the 188 rule files now satisfies OpenMath semantic closure, and
  all 6,257 rules compile in `OpenSymbolicRules.jl`.

### Added

- Documented backend-neutral integration architecture: ordered RUBI profiles
  complement procedural Risch-family integration, with verification and
  backend provenance retained by the host.
- Required `domain` and `title` manifest fields for the Integration profile.

- `semantics` block in `rule-file.schema.json` to map local functions to OpenMath Content Dictionaries for unambiguous semantics
- A stable `identity` for every generated rule file. Together with its local
  rule `id`, it identifies each of the 6,257 rules across the full profile.
- Cross-file identity validation in `scripts/validate.sh` and CI.
- Exact duplicate-rule baseline validation in CI. The baseline records all
  359 legacy Rubi duplicate groups and rejects new or altered groups.
- Machine-readable Rubi provenance for every converted rule.
- Run the converter drift check for generated rules, tests, and Specification
  updates, using Julia 1.13.
- EARS specification (159 requirements) for OSR v0.1.0-draft
- RFC describing the design rationale and format overview

### Changed
- Updated the Specification submodule to the latest revision, including
  semantic-closure validation and refined transform/proof-trace requirements.
- Parallelized JSON-schema fixture validation in CI in small batches while
  retaining validation of every generated rule and test file.

- Rebranded project to Open Symbolic Rules (OSR) - Integration Module
- Updated README to reflect OSR architecture and OpenMath semantic bridging
- 4 JSON Schema files (draft-07): `osr-expr`, `rule-file`, `test-file`, `meta`
- Sample rule file with 3 linear binomial rules (RUBI Section 1.1.1)
- Sample test fixture file with 3 corresponding test problems
- Load manifest (`rules/meta.json`) with 9-section RUBI taxonomy
- GitHub Actions workflow for CI schema validation
- Local validation script (`validate.sh`)
- Schema validation documentation (`docs/schema-validation.md`)
- Julia-based Mathematica-to-OSR converter (`converter/`)
- Full converted RUBI dataset: 6,257 integration rules in 221 JSON files
- Full converted test suite: 72,523 test problems in 215 JSON files
- Updated `rules/meta.json` manifest with complete load_order (221 entries) and converter metadata
- Predicate catalogue (77 predicates), utility function catalogue (54 + 28 structural), and operator catalogue per EARS spec
- Completed the rename of the format from PIRF to OSR across the RFC, the contribution guide, and the rule manifest

### Fixed

- Emit OpenMath symbols in the `openmath:<cd>#<symbol>` spelling required by `rule-file.schema.json`, so every converted rule file now validates
- Preserve alphanumeric RUBI section labels such as `1.1.2.x` and `7.1.4a`
  instead of truncating them during conversion.
- Map RUBI's `Int` to `openmath:calculus1#int` and its `Log` to `openmath:transc1#ln`: `Int` is an indefinite integral, and `Log` is the natural logarithm rather than OpenMath's base-taking `log`
- Assert the `expression` and `expected_result` field names that `test-file.schema.json` defines in the converter's test-tuple test
