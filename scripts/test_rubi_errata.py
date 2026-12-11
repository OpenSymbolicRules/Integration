"""Regression witnesses for the RUBI errata in docs/rubi-errata.json.

Records either replace a shipped rule or enable an omitted source rule with
added guards.

Each record names a shipped rule by file identity, local ID and payload digest
and gives its replacement. These tests check that the records still match the
shipped rules, and evaluate the original and the corrected rules at explicit
points: the original disagrees with its integrand, the replacement agrees."""
import copy
import cmath
import hashlib
import json
import math
import unittest
from pathlib import Path

from check_duplicate_rules import canonical_payload

ROOT = Path(__file__).resolve().parents[1]
COMPAT = "61e9c18ea248061cd83c67882f7c91a73cef912d"
RELEASE = "f7fa0fd7bfacd326bc9e125473c5bad41cfad4e4"
# Replacements whose pattern differs from the source (issue #21).
MIXED_PATTERNS = {("4.5.9", 24, COMPAT), ("4.5.9", 26, COMPAT), ("4.5.9", 18, RELEASE), ("4.5.9", 20, RELEASE)}


def records():
    return json.loads((ROOT / "docs/rubi-errata.json").read_text())


def digest(rule):
    return hashlib.sha256(canonical_payload(rule).encode()).hexdigest()


def shipped(item):
    base = ROOT / ("rules" if item["source_revision"] == COMPAT else "editions/rubi-4.17.3.0/rules")
    doc = json.loads((base / item["file"]).read_text())
    return doc, next(r for r in doc["rules"] if r["id"] == item["rule_id"])


def evaluate(expr, env, funcs):
    """Numeric value of an OSR expression; pattern names lose their `_`/`.` suffix."""
    if isinstance(expr, str):
        return env[expr.rstrip("._")]
    if not isinstance(expr, list):
        return expr
    head, *args = expr
    ops = {"Add": lambda *xs: sum(xs), "Multiply": lambda *xs: math.prod(xs),
           "Star": lambda *xs: math.prod(xs), "Power": pow, "Log": math.log,
           "Csc": lambda x: 1 / math.sin(x), "csc": lambda x: 1 / math.sin(x), "Cos": math.cos,
           "IntPart": math.trunc, "FracPart": lambda n: n - math.trunc(n)}
    name = head.rstrip("._")
    fn = funcs.get(name) or ops[name]
    return fn(*(evaluate(a, env, funcs) for a in args))


def derivative(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def replacements():
    return [r for r in records() if r["action"] == "replace"]


class ErrataRecords(unittest.TestCase):
    def test_records_match_the_shipped_rules(self):
        manifest = json.loads((ROOT / "rules/meta.json").read_text())
        self.assertEqual(COMPAT, manifest["converter"]["source_commit"])
        self.assertEqual({r["action"] for r in records()}, {"replace", "enable"})
        seen = set()
        for item in replacements():
            with self.subTest(item=(item["file_identity"], item["rule_id"])):
                doc, rule = shipped(item)
                self.assertEqual(doc["identity"], item["file_identity"])
                self.assertEqual(item["payload_sha256"], digest(rule))
                self.assertEqual(item["action"], "replace")
                self.assertEqual(item["replacement_sha256"], digest(item["replacement"]))
                self.assertNotEqual(item["payload_sha256"], item["replacement_sha256"])
                pattern = json.dumps(rule["pattern"])
                if (item["section"], item["rule_id"], item["source_revision"]) in MIXED_PATTERNS:
                    # The source mixes csc and sec under one substitution; only that head changes.
                    self.assertEqual(pattern.count('"sec"'), 1)
                    pattern = pattern.replace('"sec"', '"csc"')
                self.assertEqual(pattern, json.dumps(item["replacement"]["pattern"]))
                self.assertTrue(item["issue"].startswith("https://github.com/OpenSymbolicRules/Integration/issues/"))
                if item["source_revision"] == COMPAT:
                    self.assertIn(item["file"], manifest["load_order"])
                    self.assertIsInstance(item["source_line"], int)
                else:
                    self.assertEqual(item["source_revision"], RELEASE)
                    self.assertIsInstance(item["source_cell"], int)
                seen.add((item["section"], item["source_revision"]))
        # Thirty-three replacements in the compatibility lineage, thirty-four in the release.
        self.assertEqual(len(replacements()), 67)
        self.assertEqual(len(seen), 31)


class CoshIntegralGuard(unittest.TestCase):
    def test_unary_sign_guard_and_fallback(self):
        fixes = [r for r in replacements() if r["issue"].endswith("/18")]
        self.assertCountEqual([(r["source_revision"], r["section"], r["rule_id"]) for r in fixes],
                              [(COMPAT, "4.1.10", 5), (RELEASE, "4.1.10", 5)])
        for item in fixes:
            doc, original = shipped(item)
            rules = doc["rules"]
            sibling = rules[rules.index(original) + 1]
            new = item["replacement"]
            self.assertEqual((sibling["id"], sibling["pattern"]), (6, new["pattern"]))
            self.assertEqual(sibling["constraints"], original["constraints"][:-1])
            self.assertEqual(new["result"], original["result"])
            sign_arg = ["Multiply", "c", "f", "fz", ["Power", "d", -1]]
            self.assertEqual(original["constraints"][-1], ["NegQ", sign_arg, 0])
            self.assertEqual(new["constraints"], sibling["constraints"] + [["NegQ", sign_arg]])
            # On real numeric arguments only, Rubi's NegQ is strict negativity.
            # For these small complex arguments the Chi series converges rapidly.
            def chi(z):
                return cmath.log(z) + sum(z**(2*k) / (2*k * math.factorial(2*k))
                                          for k in range(1, 21))
            funcs = dict(NegQ=lambda q: q < 0, CoshIntegral=chi, EqQ=lambda a, b: abs(a-b) < 1e-12,
                         Complex=complex, sin=cmath.sin)
            for c in (-2, 0, 2):
                env = dict(d=1, f=1, fz=1, c=c, e=math.pi/2 + c*1j, Pi=math.pi,
                           ImaginaryI=1j, x=0.5j)
                self.assertTrue(evaluate(new["constraints"][1], env, funcs))
                self.assertEqual(evaluate(new["constraints"][-1], env, funcs), c < 0)
                chosen = new if c < 0 else sibling
                value = derivative(lambda x: evaluate(chosen["result"], {**env, "x": x}, funcs), env["x"])
                self.assertAlmostEqual(value, evaluate(new["pattern"][1], env, funcs), places=7)


class UnboundUWitness(unittest.TestCase):
    def cases(self, revision, section):
        return {r["rule_id"]: r for r in replacements() if r["source_revision"] == revision
                and r["section"] == section and r["issue"].endswith("/15")}

    def test_literal_private_symbol_in_guards(self):
        for revision, first in ((COMPAT, 86), (RELEASE, 30)):
            cases = self.cases(revision, "1.4.1")
            self.assertEqual(set(cases), set(range(first, first + 4)))
            for ordinal, item in sorted(cases.items()):
                with self.subTest(revision=revision, rule=ordinal):
                    _, original = shipped(item)
                    new = item["replacement"]
                    prefix, last = original["constraints"][:-1], original["constraints"][-1]
                    if ordinal == first:
                        self.assertEqual(last, ["Or", ["ILtQ", "p", 0], ["Not", ["PolyQ", "u", "x"]]])
                        self.assertEqual(new["constraints"], prefix + [["ILtQ", "p", 0]])
                    else:
                        self.assertEqual(last, ["Not", ["And", ["EqQ", "p", 1], ["EqQ", "u", 1]]])
                        self.assertEqual(new["constraints"], prefix)
                    self.assertEqual(new["result"], original["result"])
                    self.assertNotIn('"u"', json.dumps(new))

    def test_unweighted_trig_residual(self):
        funcs = {"sin": math.sin, "cos": math.cos, "sec": lambda x: 1 / math.cos(x),
                 "csc": lambda x: 1 / math.sin(x)}
        funcs.update({name.title(): fn for name, fn in funcs.items()})
        for revision in (COMPAT, RELEASE):
            for section in ("4.1.9", "4.5.9"):
                cases = self.cases(revision, section)
                self.assertEqual(set(cases), {3, 4})
                for ordinal, item in cases.items():
                    with self.subTest(revision=revision, section=section, rule=ordinal):
                        _, original = shipped(item)
                        new = item["replacement"]
                        self.assertEqual(new["constraints"], original["constraints"])
                        *factors, residual = original["result"]
                        head, weight, body = residual[1]
                        self.assertEqual((residual[0], residual[2], head, weight), ("Int", "x", "Multiply", "u"))
                        self.assertEqual(new["result"], [*factors, ["Int", body, "x"]])
                        # a=c=1, b=2, p=1/2: on (0, pi/2) the extracted factor is 1/2.
                        for x in (0.25, 0.75, 1.25):
                            env = dict(a=1, b=2, c=1, n=1, n2=2, d=0, e=1, p=0.5, x=x)
                            target = evaluate(new["pattern"][1], env, funcs)
                            factor = math.prod(evaluate(f, env, funcs) for f in factors[1:])
                            self.assertAlmostEqual(factor, 0.5)
                            self.assertAlmostEqual(factor * evaluate(body, env, funcs), target)
                            self.assertAlmostEqual(factor * evaluate(residual[1], {**env, "u": 3}, funcs),
                                                   3 * target)
                            self.assertGreater(target, 0)


class EnabledDerivativeRules(unittest.TestCase):
    """9.1 cells 1 and 8 (issue #13): omitted source rules enabled with IGtQ[n, 0]."""

    def test_enabled_rules(self):
        from test_derivative_examples import check_instance
        ledger = json.loads((ROOT / "editions/rubi-4.17.3.0/coverage.json").read_text())
        section, = (f for f in ledger["files"] if f["source_path"].startswith("9 Miscellaneous/9.1 "))
        omitted = {o["ordinal"]: o for o in section["omitted"]}
        items = [r for r in records() if r["action"] == "enable"]
        self.assertEqual(sorted((r["source_revision"], r["source_cell"]) for r in items),
                         sorted((rev, c) for rev in (COMPAT, RELEASE) for c in (1, 8)))
        for item in items:
            with self.subTest(item=(item["source_revision"], item["source_cell"])):
                base = ROOT / ("rules" if item["source_revision"] == COMPAT else "editions/rubi-4.17.3.0/rules")
                doc = json.loads((base / item["file"]).read_text())
                self.assertEqual(doc["identity"], item["file_identity"])
                ids = [r["id"] for r in doc["rules"]]
                self.assertNotIn(item["rule_id"], ids)
                following = next(r for r in doc["rules"] if r["id"] == item["insert_before"])
                self.assertTrue(following["provenance"]["sources"][0]["locator"].endswith(
                    f"#{item['source_cell'] + 1}"))
                source = omitted[item["source_cell"]]
                # The source rule with the guards proposed by the ledger appended.
                self.assertEqual(item["added_constraints"], source["order_and_divisor_guards"])
                expected = {k: source["source_rule"][k] for k in ("pattern", "result")}
                expected["constraints"] = source["source_rule"]["constraints"] + item["added_constraints"]
                self.assertEqual(item["rule"], expected)
                self.assertEqual(item["rule_sha256"], digest(item["rule"]))
                self.assertEqual(item["proof"], source["real_interpretation"]["source"])
                self.assertEqual(item["lean_declaration"], source["real_interpretation"]["theorem"])
                # Differentiate the result at polynomial witnesses (order 2).
                for x in (0.8, 1.125):
                    self.assertTrue(check_instance(item["rule"], item["source_cell"], x, 0.5, -0.25))


class CosecantWitness(unittest.TestCase):
    """RUBI 4.5.2.1 #47 (release cell 48): Cos for Csc in the residual integral."""

    env = dict(a=1, b=1, c=1, d=1, e=0, f=1, m=1, n=0.5, p=2, x=math.pi / 2)

    def test_residual_integrand_at_pi_over_two(self):
        for item in replacements():
            if item["section"] != "4.5.2.1":
                continue
            with self.subTest(revision=item["source_revision"]):
                _, rule = shipped(item)
                self.assertEqual(item["lean_declaration"], "OSRTest.RubiCosecant.wrong_residual")
                self.assertEqual(rule["constraints"][0],
                                 ["FreeQ", ["List", "a", "b", "c", "d", "e", "f", "m", "n", "p"], "x"])
                self.assertFalse(self.env["n"].is_integer())
                for payload, residual_value in ((rule, 0), (item["replacement"], 2)):
                    head, *factors, residual = payload["result"]
                    self.assertEqual((payload["pattern"][0], residual[0], residual[2]), ("Int", "Int", "x"))
                    # The input integrand is 2 and the extracted factor is identically 1 near π/2,
                    # so the residual integrand must be 2 there; the source's cosine gives 0.
                    self.assertAlmostEqual(evaluate(payload["pattern"][1], self.env, {}), 2)
                    factor = lambda x: math.prod(evaluate(f, {**self.env, "x": x}, {}) for f in factors)
                    self.assertAlmostEqual(factor(self.env["x"]), 1)
                    self.assertAlmostEqual(derivative(factor, self.env["x"]), 0, places=6)
                    self.assertAlmostEqual(evaluate(residual[1], self.env, {}), residual_value)


class LogarithmicSubstitutionWitness(unittest.TestCase):
    """8.1 #52, 8.2 #53, 8.4 #27 and 8.5 #27: Int[F[d (a + b Log[c x^n])]/x, x].

    The identity does not depend on F; F = erf is used as a differentiable stand-in.
    The witness is the one of issue #12: a = 0, b = c = d = n = 1 at x = 1."""

    env = dict(a=0.0, b=1.0, c=1.0, d=1.0, n=1.0)
    funcs = {"F": math.erf}

    def test_original_and_replacement(self):
        items = [r for r in replacements() if r["section"] in ("8.1", "8.2", "8.4", "8.5")
                 and r["replacement"]["result"][-1][0] == "Subst"
                 and r["replacement"]["result"][-1][1][0] == "Int"
                 and "Log" in json.dumps(r["replacement"]["result"][-1][3])]
        self.assertEqual(len(items), 8)
        for item in items:
            with self.subTest(item=(item["section"], item["source_revision"])):
                _, rule = shipped(item)
                env = dict(self.env)
                integrand = lambda x: evaluate(rule["pattern"][1], {**env, "x": x}, self.funcs)
                # Source: the coefficient times F evaluated at the substituted argument.
                *factors, subst = rule["result"][1:]
                self.assertEqual(subst[0], "Subst")
                coef = math.prod(evaluate(f, env, {}) for f in factors)
                original = lambda x: coef * evaluate(subst[1], {**env, "x": evaluate(subst[3], {**env, "x": x}, {})}, self.funcs)
                self.assertAlmostEqual(integrand(1.0), 0.0)
                self.assertAlmostEqual(derivative(original, 1.0), 2 / math.sqrt(math.pi), places=6)
                # Replacement: the derivative of coef * Φ(L(x)) with Φ' = body is coef * body(L) L'.
                *factors, subst = item["replacement"]["result"][1:]
                self.assertEqual((subst[0], subst[1][0], subst[1][2], subst[2]), ("Subst", "Int", "x", "x"))
                coef = math.prod(evaluate(f, env, {}) for f in factors)
                body, target = subst[1][1], subst[3]
                for x in (0.4, 1.0, 2.7):
                    L = lambda y: evaluate(target, {**env, "x": y}, {})
                    value = coef * evaluate(body, {**env, "x": L(x)}, self.funcs) * derivative(L, x)
                    self.assertAlmostEqual(value, integrand(x), places=6)

    def test_member_condition_names_the_function(self):
        for item in replacements():
            if item["section"] in ("8.4", "8.5"):
                with self.subTest(item=(item["section"], item["source_revision"])):
                    _, rule = shipped(item)
                    self.assertIn(["MemberQ", rule["constraints"][-1][1], "x"], rule["constraints"])
                    self.assertIn(["MemberQ", rule["constraints"][-1][1], "F"],
                                  item["replacement"]["constraints"])


class ProportionalSubstitutionWitness(unittest.TestCase):
    """8.1 #69 and 3.3 #33: u = d + e x maps g + h x to g u/d only when e g = d h."""

    funcs = {"F": math.erf}

    def check(self, item, env, holds):
        payload = item["replacement"]
        integrand = lambda x: evaluate(payload["pattern"][1], {**env, "x": x}, self.funcs)
        *factors, subst = payload["result"][1:]
        coef = math.prod(evaluate(f, env, {}) for f in factors)
        body, target = subst[1][1], subst[3]
        for x in (0.3, 1.1):
            U = lambda y: evaluate(target, {**env, "x": y}, {})
            value = coef * evaluate(body, {**env, "x": U(x)}, self.funcs) * derivative(U, x)
            if holds:
                self.assertAlmostEqual(value, integrand(x), places=6)
            else:
                self.assertGreater(abs(value - integrand(x)), 1e-3)

    def test_condition(self):
        items = [r for r in replacements() if r["section"] in ("3.3",) or (r["section"] == "8.1" and
                 r["replacement"]["result"][-1][3] == ["Add", "d", ["Multiply", "e", "x"]])]
        self.assertEqual(len(items), 4)
        for item in items:
            with self.subTest(item=(item["section"], item["source_revision"])):
                _, rule = shipped(item)
                wrong = ["EqQ", ["Add", ["Multiply", "e", "f"], ["Multiply", -1, "d", "g"]], 0]
                right = ["EqQ", ["Add", ["Multiply", "e", "g"], ["Multiply", -1, "d", "h"]], 0]
                self.assertIn(wrong, rule["constraints"])
                self.assertIn(right, item["replacement"]["constraints"])
                self.assertNotIn(wrong, item["replacement"]["constraints"])
                self.assertIn("h", next(k for k in item["replacement"]["constraints"] if k[0] == "FreeQ")[1])
                self.assertEqual(rule["result"], item["replacement"]["result"])
                base = dict(a=0.5, b=0.7, c=1.3, d=2.0, e=3.0, m=2.0, n=1.0, p=2.0)
                # The source condition e f = d g holds, the corrected one fails: the rule is false.
                self.check(item, {**base, "f": 2.0, "g": 3.0, "h": 1.0}, holds=False)
                # The corrected condition e g = d h holds: the rewrite is an identity.
                self.check(item, {**base, "f": 0.9, "g": 2.0, "h": 3.0}, holds=True)


def lean_evidence(index, issue):
    """(revision, section, id, digest) pairs of a Lean evidence index, and of the live
    replacements of an issue. Each theorem must be stated and have its axioms printed."""
    reviewed = []
    for group in json.loads((ROOT / "verification" / index).read_text()):
        lean = (ROOT / "verification" / group["file"]).read_text()
        theorem = group["theorem"]
        assert f"theorem {theorem} " in lean, theorem
        assert f"#print axioms {theorem}\n" in lean, theorem
        assert "sorry" not in lean
        for record in group["records"]:
            reviewed.append((record["revision"], group["section"], record["id"],
                             record["replacement_sha256"]))
    expected = [(r["source_revision"], r["section"], r["rule_id"], digest(r["replacement"]))
                for r in replacements() if r["issue"].endswith(issue)]
    return reviewed, expected


def split_product(expr):
    """Coefficient factors and last operand of a Multiply, or of a release Star."""
    if expr[0] == "Star":
        return [expr[1]], expr[2]
    assert expr[0] == "Multiply"
    return expr[1:-1], expr[-1]


class Issue16Witness(unittest.TestCase):
    """5.3.2 #17-#18, 4.3.9 #31-#32, 8.6 #19 and 4.1.7 #51 (issue #16), in both lineages.

    Each rule returns coef * Int[body, x], or coef * Subst[Int[body, x], x, U], with coef
    locally constant, so its derivative is coef * body (resp. coef * body(U) U')."""

    trig = {"sin": math.sin, "cos": math.cos, "tan": math.tan, "cot": lambda x: 1 / math.tan(x)}
    trig.update({name.title(): fn for name, fn in trig.items()})

    def cases(self, section, count=4):
        items = [r for r in replacements() if r["section"] == section and r["issue"].endswith("/16")]
        self.assertEqual(sorted(r["source_revision"] for r in items), sorted([COMPAT, RELEASE] * (count // 2)))
        return items

    def chain(self, result, env, funcs, x):
        """coef(x) and the derivative of the result at x, given that Int[body, x]' = body."""
        factors, last = split_product(result)
        coef = lambda y: math.prod(evaluate(f, {**env, "x": y}, funcs) for f in factors)
        self.assertAlmostEqual(derivative(coef, x), 0, places=6)
        if last[0] == "Int":
            return coef(x) * evaluate(last[1], {**env, "x": x}, funcs)
        self.assertEqual((last[0], last[1][0], last[1][2], last[2]), ("Subst", "Int", "x", "x"))
        U = lambda y: evaluate(last[3], {**env, "x": y}, funcs)
        return coef(x) * evaluate(last[1][1], {**env, "x": U(x)}, funcs) * derivative(U, x)

    def test_scoped_lean_evidence_matches_reviewed_replacements(self):
        reviewed, expected = lean_evidence("RubiErrata16.json", "/16")
        self.assertEqual(len(expected), 12)
        self.assertCountEqual(reviewed, expected)

    def test_arctan_keeps_the_power(self):
        funcs = {"Atan": math.atan, "Acot": lambda z: math.atan(1 / z)}
        env = dict(a=0.5, b=1.2, c=0.8, d=1.7, m=1.5, n=2, p=2)
        for item in self.cases("5.3.2"):
            with self.subTest(item=(item["rule_id"], item["source_revision"])):
                _, rule = shipped(item)
                self.assertEqual(rule["constraints"], item["replacement"]["constraints"])
                for x in (0.4, 0.9, 1.6):
                    target = evaluate(rule["pattern"][1], {**env, "x": x}, funcs)
                    self.assertGreater(abs(self.chain(rule["result"], env, funcs, x) - target), 1e-3)
                    self.assertAlmostEqual(self.chain(item["replacement"]["result"], env, funcs, x), target)

    def flipped(self, result):
        """The source result with the opposite prefactor sign: the first revision of PR 17."""
        head, local, body = copy.deepcopy(result)
        coef = body[1] if body[0] == "Star" else body
        if coef[1] == -1:
            del coef[1]
        else:
            coef.insert(1, -1)
        return [head, local, body]

    def assertClose(self, value, target):
        self.assertLess(abs(value - target), 1e-6 * max(1, abs(target)))

    def test_cotangent_and_tangent_substitutions(self):
        # g = FreeFactors[Cot[d + e x], x] = 1. Non-integer m and p; the inner tan (resp. cot)
        # is positive at the first point and negative at the other two, where Python's pow
        # takes the principal branch.
        env = dict(a=0.7, b=0.4, c=1.3, d=0.3, e=1.2, m=0.6, n=2, n2=4, p=1 / 3, g=1)
        for item in self.cases("4.3.9"):
            with self.subTest(item=(item["rule_id"], item["source_revision"])):
                _, rule = shipped(item)
                self.assertEqual(rule["constraints"], item["replacement"]["constraints"])
                for payload in (rule, item["replacement"]):
                    self.assertEqual(payload["result"][1][1][:2], ["Set", "g"])
                inner = self.trig["tan" if item["rule_id"] in (25, 31) else "cot"]
                for x in (0.4, -0.9, 1.8):
                    target = evaluate(rule["pattern"][1], {**env, "x": x}, self.trig)
                    self.assertEqual(inner(env["d"] + env["e"] * x) > 0, x == 0.4)
                    self.assertGreater(abs(self.chain(rule["result"][2], env, self.trig, x) - target), 1e-3)
                    self.assertClose(self.chain(item["replacement"]["result"][2], env, self.trig, x), target)
                    if x == 0.4:
                        # Where the inner function is positive the source is off by its sign only.
                        self.assertClose(self.chain(rule["result"][2], env, self.trig, x), -target)

    def test_reciprocal_powers_stay_inside(self):
        # The PR 17 review counterexample: tan = cot = -1, so the integrand is -1, and
        # m - 2 n p = 0. With the extracted power the sign-corrected rule gives +1.
        env = dict(a=1, b=-1, c=1, d=0, e=1, m=1, n=2, n2=4, p=0.25, g=1)
        x = -math.pi / 4
        for item in self.cases("4.3.9"):
            with self.subTest(item=(item["rule_id"], item["source_revision"])):
                _, rule = shipped(item)
                target = evaluate(rule["pattern"][1], {**env, "x": x}, self.trig)
                self.assertAlmostEqual(target, -1)
                self.assertAlmostEqual(self.chain(self.flipped(rule["result"])[2], env, self.trig, x), 1, places=6)
                self.assertAlmostEqual(self.chain(item["replacement"]["result"][2], env, self.trig, x), -1, places=6)

    def test_gamma_residual_integral(self):
        # Gamma[2, z] = (1 + z) e^-z is the upper incomplete gamma function of order 2.
        def gamma(s, z):
            self.assertEqual(s, 2)
            return (1 + z) * math.exp(-z)
        funcs = {"Gamma": gamma}
        env = dict(a=0.3, b=0.7, c=1.5, d=0.9, n=2, p=2)
        for item in self.cases("8.6", 2):
            with self.subTest(revision=item["source_revision"]):
                _, rule = shipped(item)
                self.assertEqual(item["replacement"]["constraints"], rule["constraints"] + [["NeQ", "n", 0]])
                factors, subst = split_product(rule["result"])
                self.assertEqual((subst[0], subst[1][0]), ("Subst", "Gamma"))
                coef = math.prod(evaluate(f, env, funcs) for f in factors)
                original = lambda y: coef * evaluate(subst[1], {**env, "x": evaluate(subst[3], {**env, "x": y}, funcs)}, funcs)
                for x in (0.4, 1.0, 2.7):
                    target = evaluate(rule["pattern"][1], {**env, "x": x}, funcs)
                    self.assertGreater(abs(derivative(original, x) - target), 1e-3)
                    self.assertAlmostEqual(self.chain(item["replacement"]["result"], env, funcs, x), target, places=6)

    def test_gamma_guard_rejects_n_zero(self):
        # 1/n is undefined at n = 0, where the integrand Gamma[p, d (a + b Log[c])]/x is finite.
        for item in self.cases("8.6", 2):
            with self.subTest(revision=item["source_revision"]):
                _, rule = shipped(item)
                for n, admitted in ((0, False), (2, True), (-1.5, True)):
                    env = dict(a=1, b=1, c=1, d=1, p=1, n=n)
                    rejects = lambda constraints: any(
                        k[0] == "NeQ" and evaluate(k[1], env, {}) == evaluate(k[2], env, {}) for k in constraints)
                    self.assertFalse(rejects(rule["constraints"]))
                    self.assertEqual(rejects(item["replacement"]["constraints"]), not admitted)

    def test_sine_power_under_cosine_substitution(self):
        # ff = FreeFactors[Cos[e + f x], x] = 1. Python's pow takes the principal branch for a
        # negative base, so the points with Sin[e + f x] < 0 give complex values.
        envs = (dict(a=2.0, b=0.7, c=1.3, e=0.2, f=1.1, m=1 / 3, n=1, p=0.5, ff=1),
                dict(a=2.0, b=-0.4, c=-0.8, e=0.0, f=1.0, m=-2.5, n=3, p=-1, ff=1))
        for item in self.cases("4.1.7", 2):
            _, rule = shipped(item)
            self.assertEqual(rule["constraints"], item["replacement"]["constraints"])
            for payload in (rule, item["replacement"]):
                self.assertEqual(payload["result"][1][1][:2], ["Set", "ff"])
            for env in envs:
                for t in (0.6, 1.9, 3.6, 4.4):
                    x = (t - env["e"]) / env["f"]
                    with self.subTest(revision=item["source_revision"], m=env["m"], t=t):
                        target = evaluate(rule["pattern"][1], {**env, "x": x}, self.trig)
                        self.assertGreater(abs(self.chain(rule["result"][2], env, self.trig, x) - target), 1e-3)
                        self.assertAlmostEqual(self.chain(item["replacement"]["result"][2], env, self.trig, x),
                                               target, places=6)


class Issue21Witness(unittest.TestCase):
    """Pattern variables that the source neither constrains nor carries to the result (issue #21).

    The derivative of coef * Subst[Int[body, x], x, U] is coef * body(U) U'. The factors that
    Module binds with FreeFactors are 1 in Rubi for these arguments; the replacements also hold
    for any other nonzero constant, which the tests check with 1.7."""

    trig = {"sin": math.sin, "cos": math.cos, "tan": math.tan, "cot": lambda x: 1 / math.tan(x),
            "sec": lambda x: 1 / math.cos(x), "csc": lambda x: 1 / math.sin(x)}
    trig.update({name.title(): fn for name, fn in trig.items()})
    trig["ExpandToSum"] = lambda u, x: u
    ids = {COMPAT: {"1.4.1": {107}, "4.1.0.2": {16}, "4.1.9": {43, 44, 47, 48}, "4.5.9": {19, 20, 23, 24, 26}},
           RELEASE: {"1.2.2.1": {5}, "1.4.1": {63}, "4.1.0.2": {18}, "4.1.9": {25, 26, 35, 36},
                     "4.5.9": {7, 8, 17, 18, 20}}}

    def cases(self, section=None):
        for item in replacements():
            if item["issue"].endswith("/21") and section in (None, item["section"]):
                yield item, shipped(item)[1], item["replacement"]

    def rate(self, result, env, x):
        """Derivative at x of the result, given that Int[body, x]' = body."""
        if result[0] == "Module":
            result = result[2]
        factors, last = split_product(result)
        coef = math.prod(evaluate(f, {**env, "x": x}, self.trig) for f in factors)
        if last[0] == "Int":
            return coef * evaluate(last[1], {**env, "x": x}, self.trig)
        self.assertEqual((last[0], last[1][0], last[1][2], last[2]), ("Subst", "Int", "x", "x"))
        U = lambda y: evaluate(last[3], {**env, "x": y}, self.trig)
        return coef * evaluate(last[1][1], {**env, "x": U(x)}, self.trig) * derivative(U, x)

    def assertClose(self, value, target):
        self.assertLess(abs(value - target), 1e-6 * abs(target))

    def assertDiffers(self, value, target):
        self.assertGreater(abs(value - target), 1e-4 * abs(target))

    def test_inventory(self):
        found = {COMPAT: {}, RELEASE: {}}
        for item, _, _ in self.cases():
            found[item["source_revision"]].setdefault(item["section"], set()).add(item["rule_id"])
        self.assertEqual(found, self.ids)

    def test_lean_evidence_matches_reviewed_replacements(self):
        reviewed, expected = lean_evidence("RubiErrata21.json", "/21")
        self.assertEqual(len(expected), 23)
        self.assertCountEqual(reviewed, expected)

    def test_secant_rule_keeps_the_tangent_coefficient(self):
        for item, old, new in self.cases("4.1.0.2"):
            self.assertEqual(new["constraints"], [["FreeQ", ["List", "a", "b", "e", "f", "m"], "x"],
                                                  *old["constraints"][1:]])
            for b, n in ((2, 1), (-0.7, 3), (1.5, -1), (-2, -3)):
                env = dict(a=1.3, b=b, e=0.2, f=1.1, m=3, n=n)
                for x in (0.4, 2.0, 3.3):
                    with self.subTest(revision=item["source_revision"], b=b, n=n, x=x):
                        target = evaluate(new["pattern"][1], {**env, "x": x}, self.trig)
                        self.assertClose(self.rate(new["result"], env, x), target)
                        self.assertClose(self.rate(old["result"], env, x) * b ** n, target)
                        self.assertDiffers(self.rate(old["result"], env, x), target)
                        self.assertClose(self.rate(new["result"], {**env, "b": 1}, x),
                                         self.rate(old["result"], env, x))

    def test_secant_rule_rejects_the_reported_bindings(self):
        # 4.7.7 #727: Sec[x] Tan[x]/(Sec[x]^2 + 1) with b = 1/(Sec[x]^2 + 1). The source returns Sec[x].
        for _, old, new in self.cases("4.1.0.2"):
            self.assertNotIn("b", old["constraints"][0][1])
            self.assertIn("b", new["constraints"][0][1])
            x = 0.7
            sec, tan = 1 / math.cos(x), math.tan(x)
            self.assertClose(self.rate(old["result"], dict(a=1, e=0, f=1, m=1, n=1), x), sec * tan)
            self.assertDiffers(sec * tan, sec * tan / (sec ** 2 + 1))

    def test_trinomial_exponents_are_related(self):
        relation = ["EqQ", "n2", ["Multiply", 2, "n"]]
        for item, old, new in self.cases("4.1.9"):
            self.assertNotIn('"n2"', json.dumps([old["constraints"], old["result"]]))
            self.assertEqual(new["constraints"], [old["constraints"][0], relation, *old["constraints"][1:]])
            for m, n, p in ((1, 1, 1), (3, 2, -1), (-1, 3, 0.5), (5, 1, 1.5)):
                env = dict(a=2, b=0.7, c=1.3, d=0.1, e=1.2, f=0.9, g=1, m=m, n=n, n2=2 * n, p=p)
                for x in (0.3, 0.6, 0.9):
                    with self.subTest(revision=item["source_revision"], rule=item["rule_id"], env=env, x=x):
                        target = evaluate(new["pattern"][1], {**env, "x": x}, self.trig)
                        self.assertClose(self.rate(new["result"], env, x), target)
                        self.assertClose(self.rate(new["result"], {**env, "g": 1.7}, x), target)
                        self.assertClose(self.rate(old["result"], env, x), target)
                        unrelated = evaluate(old["pattern"][1], {**env, "n2": 2 * n + 1, "x": x}, self.trig)
                        self.assertDiffers(self.rate(old["result"], env, x), unrelated)

    def test_quartic_exponents_are_related(self):
        for _, old, new in self.cases("1.2.2.1"):
            self.assertEqual(new["result"], old["result"])
            self.assertEqual(new["constraints"], [["FreeQ", ["List", "a", "b", "c", "d", "e", "n", "p"], "x"],
                                                  ["EqQ", "n2", ["Multiply", 2, "n"]], *old["constraints"][1:]])
            # b^2 = 4 a c and 2 c d = b e.
            for q in (-3, 1, 3):
                env = dict(a=4.5, b=6, c=2, d=1.5, e=1, n=1.5, n2=3, p=0.25, q=q, u=1.1, x=0.8)
                self.assertClose(self.rate(new["result"], env, 0.8), evaluate(new["pattern"][1], env, self.trig))
                other = evaluate(new["pattern"][1], {**env, "n2": 4}, self.trig)
                self.assertDiffers(self.rate(old["result"], env, 0.8), other)

    def test_secant_trinomials_keep_every_coefficient(self):
        for item, old, new in self.cases("4.5.9"):
            even = item["rule_id"] == (26 if item["source_revision"] == COMPAT else 20)
            self.assertEqual(new["constraints"], old["constraints"])
            heads = json.dumps(new["pattern"])
            self.assertFalse('"sec"' in heads and '"csc"' in heads)
            for m, n, p in (((2, 2, 1), (4, 2, -1), (-2, 4, 0.5)) if even else
                            ((1, 1, 1), (3, 2, -1), (-1, 3, 2), (5, 1, -2))):
                env = dict(a=2, b=0.7, c=1.3, d=0.1, e=1.2, f=1, m=m, n=n, n2=2 * n, p=p)
                for x in (0.2, 0.5, 0.9):
                    with self.subTest(revision=item["source_revision"], rule=item["rule_id"], env=env, x=x):
                        target = evaluate(new["pattern"][1], {**env, "x": x}, self.trig)
                        self.assertClose(self.rate(new["result"], env, x), target)
                        self.assertClose(self.rate(new["result"], {**env, "f": 1.7}, x), target)
                        source = evaluate(old["pattern"][1], {**env, "x": x}, self.trig)
                        self.assertDiffers(self.rate(old["result"], env, x), source)

    def test_monomial_factor_uses_its_own_coefficient(self):
        for _, old, new in self.cases("1.4.1"):
            self.assertEqual(new["constraints"], old["constraints"])
            env = dict(a=2, b=0.7, c=1.3, d=0.4, e=1.2, f=3, m=0.5, n=0.5, p=1.5, x=0.8)
            funcs = {**self.trig, "Simp": lambda u: u}
            value = lambda rule: math.prod(evaluate(f, env, funcs) for f in (
                *split_product(rule["result"])[0], split_product(rule["result"])[1][1]))
            target = evaluate(new["pattern"][1], env, funcs)
            self.assertClose(value(new), target)
            self.assertClose(value(old) * (3 / 1.3) ** 0.5, target)
            self.assertDiffers(value(old), target)


if __name__ == "__main__":
    unittest.main()
