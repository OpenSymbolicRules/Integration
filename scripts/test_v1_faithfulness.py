#!/usr/bin/env python3
"""Regression tests for the v0.1 → v1 faithfulness check."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("v1_faithfulness.py")
SEM = {"Int": "openmath:calculus1#int", "Multiply": "openmath:arith1#times",
       "Add": "openmath:arith1#plus", "Power": "openmath:arith1#power",
       "Sin": "openmath:transc1#sin"}


def oms(cd, name):
    return {"kind": "OMS", "cd": cd, "name": name}


def oma(cd, name, *args):
    return {"kind": "OMA", "applicant": oms(cd, name), "arguments": list(args)}


def omv(n):
    return {"kind": "OMV", "name": n}


def lam(body):
    return {"kind": "OMBIND", "binder": oms("fns1", "lambda"), "variables": [omv("x")],
            "object": body}


class ArctangentTests(unittest.TestCase):
    def test_angle_arity_and_coordinate_order(self):
        from v1_faithfulness import convert
        for head in ("Atan", "Atan2"):
            binary = {head: "openmath:transc2#arctan"}
            self.assertEqual(convert([head, "x", "y"], binary, "x"),
                             oma("transc2", "arctan", omv("x"), omv("y")))
            with self.assertRaisesRegex(ValueError, "transc2#arctan"):
                convert([head, "x"], binary, "x")
        unary = {"Atan": "openmath:transc1#arctan"}
        self.assertEqual(convert(["Atan", "y"], unary, "x"), oma("transc1", "arctan", omv("y")))
        with self.assertRaisesRegex(ValueError, "transc1#arctan"):
            convert(["Atan", "x", "y"], unary, "x")


class FaithfulnessTests(unittest.TestCase):
    def run_check(self, v1_rule, constraints=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "rules").mkdir()
            rule = {"id": 1, "pattern": ["Int", ["Multiply", "a_", "b.", ["Sin", "x_"]], "x_symbol"],
                    "result": ["Add", ["Multiply", "a", "b", "x"], ["Int", ["Sin", "x"], "x"]],
                    "constraints": constraints or [["FreeQ", ["List", "a", "b"], "x"], ["NeQ", "a", 0],
                                    ["LtQ", "b", 1]]}
            (root / "rules" / "f.json").write_text(json.dumps(
                {"identity": "rubi:t", "semantics": SEM, "rules": [rule]}))
            (root / "v1.json").write_text(json.dumps({"rules": [v1_rule]}))
            return subprocess.run(
                [sys.executable, str(SCRIPT), "--rules", str(root / "rules"), str(root / "v1.json")],
                capture_output=True, text=True)

    def good(self):
        sin_x = oma("transc1", "sin", omv("x"))
        hole = {"kind": "OMA", "applicant": oma("calculus1", "int", lam(sin_x)),
                "arguments": [omv("x")]}
        return {
            "id": "t", "legacy_id": "rubi:t:1",
            "pattern": oma("calculus1", "int", lam(
                oma("arith1", "times", oma("arith1", "times", omv("a"), omv("b")), sin_x))),
            "replacement": lam(oma("arith1", "plus", oma("arith1", "times",
                oma("arith1", "times", omv("a"), omv("b")), omv("x")), hole)),
            "conditions": [oma("relation1", "neq", omv("a"), {"kind": "OMI", "integer": 0}),
                           oma("relation1", "gt", {"kind": "OMI", "integer": 1}, omv("b"))],
            "independent": [{"variable": "b", "of": "x"}, {"variable": "a", "of": "x"}],
        }

    def test_eqq_becomes_relation1_eq(self):
        rule = self.good()
        rule["conditions"] = [oma("relation1", "eq", omv("a"), {"kind": "OMI", "integer": 0}),
                              oma("relation1", "gt", {"kind": "OMI", "integer": 1}, omv("b"))]
        constraints = [["FreeQ", ["List", "a", "b"], "x"], ["EqQ", "a", 0], ["LtQ", "b", 1]]
        result = self.run_check(rule, constraints)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        rule["conditions"][0] = oma("relation1", "neq", omv("a"), {"kind": "OMI", "integer": 0})
        self.assertEqual(self.run_check(rule, constraints).returncode, 1)

    def test_faithful_rule_passes(self):
        result = self.run_check(self.good())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("1 faithful", result.stdout)

    def test_right_nested_product_is_reported(self):
        rule = self.good()
        rule["pattern"] = oma("calculus1", "int", lam(oma("arith1", "times", omv("a"),
            oma("arith1", "times", omv("b"), oma("transc1", "sin", omv("x"))))))
        result = self.run_check(rule)
        self.assertEqual(result.returncode, 1)
        self.assertIn("pattern differs", result.stdout)

    def test_missing_condition_is_reported(self):
        rule = self.good()
        rule["conditions"] = rule["conditions"][:1]
        result = self.run_check(rule)
        self.assertEqual(result.returncode, 1)
        self.assertIn("conditions differ", result.stdout)

    def test_independence_is_compared(self):
        rule = self.good()
        rule["independent"] = [{"variable": "a", "of": "x"}]
        result = self.run_check(rule)
        self.assertEqual(result.returncode, 1)
        self.assertIn("independent differs", result.stdout)


class DocumentedIndependenceTests(FaithfulnessTests):
    def test_extra_independence_needs_a_finding(self):
        rule = self.good()
        rule["independent"].append({"variable": "z", "of": "x"})
        self.assertEqual(self.run_check(rule).returncode, 1)
        rule["findings"] = ["independence: z is declared independent of x because …"]
        result = self.run_check(rule)
        self.assertEqual(result.returncode, 0, result.stdout)


class StrengthenedConditionsTests(FaithfulnessTests):
    def test_added_condition_needs_a_finding(self):
        rule = self.good()
        rule["conditions"].append(oma("relation1", "neq", omv("b"), {"kind": "OMI", "integer": 0}))
        self.assertEqual(self.run_check(rule).returncode, 1)
        rule["findings"] = ["strengthened: the condition b ≠ 0 is added to the v0.1 conditions"]
        result = self.run_check(rule)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("1 strengthened", result.stdout)

    def test_strengthened_rule_keeps_the_original_conditions(self):
        rule = self.good()
        rule["conditions"] = rule["conditions"][1:] + [
            oma("relation1", "neq", omv("b"), {"kind": "OMI", "integer": 0})]
        rule["findings"] = ["strengthened: the condition b ≠ 0 is added to the v0.1 conditions"]
        self.assertEqual(self.run_check(rule).returncode, 1)


class GeneralizedConditionsTests(FaithfulnessTests):
    def generalized(self):
        rule = self.good()
        rule["conditions"] = [oma("relation1", "neq", omv("b"), {"kind": "OMI", "integer": 0})]
        rule["findings"] = ["generalized: original conditions were replaced; see the proof"]
        rule["provenance"] = {"method": "derived"}
        rule["verification"] = [{"domain": "real", "status": "proved", "theorem": "T.real"}]
        return rule

    def test_independently_proved_generalization_is_not_reported_faithful(self):
        result = self.run_check(self.generalized())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("1 generalized", result.stdout)

    def test_generalization_requires_proof_and_derived_provenance(self):
        rule = self.generalized()
        rule["verification"] = [{"domain": "real", "status": "unproved"}]
        self.assertEqual(self.run_check(rule).returncode, 1)
        rule = self.generalized()
        rule["provenance"] = {"method": "converted"}
        self.assertEqual(self.run_check(rule).returncode, 1)

    def test_generalization_does_not_hide_changed_pattern(self):
        rule = self.generalized()
        rule["pattern"] = omv("x")
        self.assertEqual(self.run_check(rule).returncode, 1)

    def test_generalization_is_not_also_labeled_strengthened(self):
        rule = self.generalized()
        rule["findings"].append("strengthened: additional condition")
        self.assertEqual(self.run_check(rule).returncode, 1)


class CorrectedReplacementTests(FaithfulnessTests):
    def corrected(self):
        rule = self.good()
        rule["replacement"] = lam(omv("b"))
        rule["findings"] = ["corrected: the result of the parent rule is replaced; see the proof"]
        rule["provenance"] = {"method": "derived"}
        rule["verification"] = [{"domain": "real", "status": "proved", "theorem": "T.real"}]
        return rule

    def test_proved_correction_is_reported_separately(self):
        result = self.run_check(self.corrected())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("1 corrected", result.stdout)
        self.assertIn("0 faithful", result.stdout)

    def test_changed_replacement_needs_the_finding_proof_and_provenance(self):
        rule = self.corrected()
        rule["findings"] = []
        self.assertEqual(self.run_check(rule).returncode, 1)
        rule = self.corrected()
        rule["verification"] = [{"domain": "real", "status": "unproved"}]
        self.assertEqual(self.run_check(rule).returncode, 1)
        rule = self.corrected()
        rule["provenance"] = {"method": "converted"}
        self.assertEqual(self.run_check(rule).returncode, 1)

    def test_correction_does_not_hide_changed_pattern(self):
        rule = self.corrected()
        rule["pattern"] = omv("x")
        self.assertEqual(self.run_check(rule).returncode, 1)

    def test_corrected_finding_with_unchanged_replacement_is_strengthened(self):
        rule = self.good()
        rule["conditions"].append(oma("relation1", "neq", omv("b"), {"kind": "OMI", "integer": 0}))
        rule["findings"] = ["strengthened: b ≠ 0 is appended", "corrected: the distributed variant was false"]
        result = self.run_check(rule)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("1 strengthened", result.stdout)
        self.assertIn("0 corrected", result.stdout)

    def test_correction_keeps_the_original_conditions_as_prefix(self):
        rule = self.corrected()
        rule["conditions"].append(oma("relation1", "neq", omv("b"), {"kind": "OMI", "integer": 0}))
        self.assertEqual(self.run_check(rule).returncode, 0)
        rule = self.corrected()
        rule["conditions"] = rule["conditions"][1:]
        self.assertEqual(self.run_check(rule).returncode, 1)


class ImaginaryUnitTests(unittest.TestCase):
    def test_literal_in_a_residual_integral_requires_a_carrier_mapping(self):
        from v1_faithfulness import convert
        with self.assertRaisesRegex(ValueError, "ImaginaryI"):
            convert(["Int", ["Multiply", "ImaginaryI", "x"], "x"], SEM, "x")

    def test_similarly_named_pattern_variables_still_bind(self):
        from v1_faithfulness import convert
        for atom in ("ImaginaryI_", "ImaginaryIndex", "imaginaryi"):
            with self.subTest(atom=atom):
                self.assertEqual(convert(atom, SEM, "x"), omv(atom.rstrip("_")))


class PiConventionTest(unittest.TestCase):
    def test_literal_pi_in_phase_is_the_openmath_constant(self):
        import v1_faithfulness as F
        result=F.convert(["Add", "c", ["Multiply", "Pi", ["Power", 2, -1]]], SEM, "x")
        phase=result["arguments"][1]["arguments"][0]
        self.assertEqual(phase, oms("nums1", "pi"))
        self.assertNotEqual(phase, omv("Pi"))

    def test_pattern_and_other_atoms_keep_their_binding(self):
        import v1_faithfulness as F
        for atom, variable in [("p_", "p"), ("Pi_", "Pi"), ("pi", "pi"), ("PiValue","PiValue")]:
            with self.subTest(atom=atom):
                self.assertEqual(F.convert(atom, {}, "x"), omv(variable))


class ExpConventionTest(unittest.TestCase):
    def test_power_of_e_is_the_exponential(self):
        import v1_faithfulness as F
        got = F.convert(["Power", "E", ["Multiply", "c", "x"]],
                        {"Power": "openmath:arith1#power", "Multiply": "openmath:arith1#times"}, "x")
        self.assertEqual(got, {"kind": "OMA", "applicant": {"kind": "OMS", "cd": "transc1", "name": "exp"},
                               "arguments": [{"kind": "OMA",
                                              "applicant": {"kind": "OMS", "cd": "arith1", "name": "times"},
                                              "arguments": [{"kind": "OMV", "name": "c"},
                                                            {"kind": "OMV", "name": "x"}]}]})

    def test_bare_e_is_unchanged(self):
        import v1_faithfulness as F
        self.assertEqual(F.convert("E", {}, "x"), {"kind": "OMV", "name": "E"})
        got = F.convert(["Power", "a", "E"], {"Power": "openmath:arith1#power"}, "x")
        self.assertEqual(got["applicant"]["name"], "power")


class SimpConventionTest(unittest.TestCase):
    def test_simp_is_its_first_argument(self):
        import v1_faithfulness as F
        sem = {"Multiply": "openmath:arith1#times"}
        self.assertEqual(F.convert(["Simp", ["Multiply", "c", "x"], "x"], sem, "x"),
                         F.convert(["Multiply", "c", "x"], sem, "x"))
        self.assertEqual(F.convert(["Simp", ["Multiply", "c", "x"]], sem, "x"),
                         F.convert(["Multiply", "c", "x"], sem, "x"))


class CompoundConditionTest(unittest.TestCase):
    def test_and_and_negated_equalities_flatten(self):
        import v1_faithfulness as F
        got, ind = F.conditions([["And", ["FreeQ", ["List", "a"], "x"], ["Not", ["EqQ", "a", 0]]],
                                 ["Not", ["NeQ", "b", 1]]], {}, "x")
        want, _ = F.conditions([["NeQ", "a", 0], ["EqQ", "b", 1]], {}, "x")
        self.assertEqual((got, ind), (want, {"a"}))


class InertTrigConventionTest(unittest.TestCase):
    def test_inert_trig_is_the_trig_function(self):
        import v1_faithfulness as F
        sem = {"Sin": "openmath:transc1#sin", "Csc": "openmath:transc1#csc"}
        for low, up in (("sin", "Sin"), ("csc", "Csc")):
            self.assertEqual(F.convert([low, "a"], sem, "x"), F.convert([up, "a"], sem, "x"))

    def test_trig_head_known_only_in_inert_form(self):
        import v1_faithfulness as F
        # a file whose semantics only list the inert sin still reads Sin (e.g. inside a Subst)
        got = F.convert(["Sin", "a"], {"sin": "openmath:transc1#sin"}, "x")
        self.assertEqual(got["applicant"], {"kind": "OMS", "cd": "transc1", "name": "sin"})


class AcothConventionTest(unittest.TestCase):
    def test_acoth_is_arctanh_of_the_reciprocal(self):
        import v1_faithfulness as F
        sem = {"Acoth": "openmath:transc1#arccoth", "Atanh": "openmath:transc1#arctanh",
               "Power": "openmath:arith1#power"}
        self.assertEqual(F.convert(["Acoth", "a"], sem, "x"),
                         F.convert(["Atanh", ["Power", "a", -1]], sem, "x"))


class AcotConventionTest(unittest.TestCase):
    def test_acot_is_arctan_of_the_reciprocal(self):
        import v1_faithfulness as F
        sem = {"Acot": "openmath:transc1#arccot", "Atan": "openmath:transc1#arctan",
               "Power": "openmath:arith1#power"}
        self.assertEqual(F.convert(["Acot", "a"], sem, "x"),
                         F.convert(["Atan", ["Power", "a", -1]], sem, "x"))


class OrderAndOrConditionTest(unittest.TestCase):
    def test_leq_geq_and_negated_orders_become_geq(self):
        import v1_faithfulness as F
        geq = lambda a, b: F.rel("geq", F.convert(a, {}, "x"), F.convert(b, {}, "x"))
        got, _ = F.conditions([["GeQ", "a", 0], ["LeQ", "a", 1], ["Not", ["LtQ", "b", 2]],
                               ["Not", ["GtQ", "b", 3]]], {}, "x")
        self.assertEqual(got, [geq("a", 0), geq(1, "a"), geq("b", 2), geq(3, "b")])

    def test_or_is_logic1_or(self):
        import v1_faithfulness as F
        got, _ = F.conditions([["Or", ["EqQ", "a", 0], ["GtQ", "b", 0], ["IntegerQ", "m"]]], {}, "x")
        eq, = F.conditions([["EqQ", "a", 0]], {}, "x")[0]
        gt, = F.conditions([["GtQ", "b", 0]], {}, "x")[0]
        z, = F.conditions([["IntegerQ", "m"]], {}, "x")[0]
        OR = {"kind": "OMS", "cd": "logic1", "name": "or"}
        self.assertEqual(got, [{"kind": "OMA", "applicant": OR, "arguments": [
            {"kind": "OMA", "applicant": OR, "arguments": [eq, gt]}, z]}])


class ConjunctiveNormalFormTest(unittest.TestCase):
    def test_or_of_and_distributes(self):
        import v1_faithfulness as F
        # Or[And[a, b], c] = (a or c) and (b or c)
        got, ind = F.cnf([["Or", ["And", ["EqQ", "a", 0], ["GtQ", "b", 0]], ["IntegerQ", "m"]]])
        self.assertEqual((got, ind), ([[["EqQ", "a", 0], ["IntegerQ", "m"]],
                                       [["GtQ", "b", 0], ["IntegerQ", "m"]]], set()))

    def test_negations_push_inward(self):
        import v1_faithfulness as F
        # Not[Or[a, b]] = Not a and Not b ; Not[And[a, b]] = Not a or Not b
        got, _ = F.cnf([["Not", ["Or", ["EqQ", "a", 0], ["LtQ", "b", 1]]],
                        ["Not", ["And", ["GeQ", "c", 0], ["NeQ", "d", 1]]]])
        self.assertEqual(got, [[["NeQ", "a", 0]], [["GeQ", "b", 1]], [["LtQ", "c", 0], ["EqQ", "d", 1]]])

    def test_compound_literals_and_freeq(self):
        import v1_faithfulness as F
        got, ind = F.cnf([["FreeQ", ["List", "a", "b"], "x"], ["IGtQ", "m", 0], ["IntegersQ", "p", "q"]])
        self.assertEqual((got, ind), ([[["IntegerQ", "m"]], [["GtQ", "m", 0]], [["IntegerQ", "p"]],
                                       [["IntegerQ", "q"]]], {"a", "b"}))

    def test_or_of_cnf_becomes_nested_or(self):
        import v1_faithfulness as F
        got, _ = F.conditions([["Or", ["And", ["EqQ", "a", 0], ["GtQ", "b", 0]], ["IntegerQ", "m"]]], {}, "x")
        a0, = F.conditions([["Or", ["EqQ", "a", 0], ["IntegerQ", "m"]]], {}, "x")[0]
        b0, = F.conditions([["Or", ["GtQ", "b", 0], ["IntegerQ", "m"]]], {}, "x")[0]
        self.assertEqual(got, [a0, b0])


class ComparisonArityTest(unittest.TestCase):
    def test_compares_both_adjacent_pairs(self):
        import v1_faithfulness as F
        for head in ("LtQ", "LeQ", "GtQ", "GeQ"):
            with self.subTest(head=head):
                full = [head, "a", "b", "c"]
                pair = [[head, "a", "b"], [head, "b", "c"]]
                self.assertEqual(F.conditions([full], {}, "x"), F.conditions(pair, {}, "x"))
                self.assertEqual(F.cnf([["Not", full]]),
                                 F.cnf([["Or", ["Not", pair[0]], ["Not", pair[1]]]]))

    def test_invalid_predicate_arity_fails_closed(self):
        import v1_faithfulness as F
        for guard in (["EqQ", 1], ["NeQ", 1, 2, 3], ["LtQ", 0, 1, 2, 3],
                      ["IGtQ", "m", 0, 10], ["Not", ["EqQ", 1, 2], 0]):
            with self.subTest(guard=guard), self.assertRaises(ValueError):
                F.cnf([guard])


class SubstConventionTest(unittest.TestCase):
    def test_subst_is_the_residual_integral_at_g(self):
        import v1_faithfulness as F
        sem = {"Cos": "openmath:transc1#cos", "Power": "openmath:arith1#power"}
        got = F.convert(["Subst", ["Int", ["Cos", "x"], "x"], "x", ["Power", "x", 2]], sem, "x")
        at_x = F.convert(["Int", ["Cos", "x"], "x"], sem, "x")
        self.assertEqual(got["applicant"], at_x["applicant"])
        self.assertEqual(got["arguments"], [F.convert(["Power", "x", 2], sem, "x")])


class SqrtConventionTest(unittest.TestCase):
    def test_sqrt_is_the_square_root(self):
        import v1_faithfulness as F
        got = F.convert(["Sqrt", "a"], {"Sqrt": "openmath:arith1#root"}, "x")
        self.assertEqual(got, {"kind": "OMA", "applicant": {"kind": "OMS", "cd": "arith1", "name": "root"},
                               "arguments": [{"kind": "OMV", "name": "a"}, {"kind": "OMI", "integer": 2}]})



class ReleaseFaithfulnessTests(unittest.TestCase):
    def setUp(self):
        import v1_faithfulness as checker
        from rubi_release import RELEASE, VERSION
        self.checker = checker
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.path = "1 Algebraic functions/example.m"
        self.key = f"rubi@{RELEASE}:{self.path}:2"
        self.source = {"name": "Rubi", "locator": self.path + "#2", "revision": RELEASE}
        self.rule = {"id": 2, "pattern": ["Int", "x_", "x_symbol"], "result": "x",
                     "provenance": {"sources": [dict(self.source, version=VERSION)]}}
        self.doc = {"identity": self.key.rsplit(":", 1)[0], "semantics": SEM, "rules": [self.rule]}
        self.edition = self.root / "edition"
        (self.edition / "rules").mkdir(parents=True)
        (self.edition / "coverage.json").write_text(json.dumps({"revision": RELEASE, "version": VERSION}))
        self.save()
        self.v1 = dict(checker.expected(self.rule, SEM), id="sample", legacy_id=self.key,
                       independent=[], provenance={"sources": [self.source]})
        self.pin = self.fingerprint()
        legacy = self.root / "compat"
        legacy.mkdir()
        (legacy / "f.json").write_text(json.dumps(dict(self.doc, identity="rubi:compat")))

    def save(self):
        (self.edition / "rules/f.json").write_text(json.dumps(self.doc))

    def fingerprint(self):
        from hashlib import sha256
        from check_duplicate_rules import canonical_payload
        # Independently reproduce the documented inventory serialization.
        cell = sha256(canonical_payload(self.rule).encode()).hexdigest()
        entries = [[self.doc["identity"], SEM, [[2, cell]]]]
        return sha256(json.dumps(entries, sort_keys=True, ensure_ascii=False,
                                 separators=(",", ":")).encode()).hexdigest()

    def check(self, rules):
        from contextlib import redirect_stdout, redirect_stderr
        from io import StringIO
        from unittest.mock import patch
        path = self.root / "v1.json"
        path.write_text(json.dumps({"rules": rules}))
        output = StringIO()
        with patch.object(self.checker, "RELEASE_EDITION", self.edition), \
             patch.object(self.checker, "RELEASE_INDEX_SHA256", self.pin), \
             redirect_stdout(output), redirect_stderr(output):
            status = self.checker.main(["--rules", str(self.root / "compat"), str(path)])
        return status, output.getvalue()

    def test_mixed_profiles_and_strengthening(self):
        compat = dict(self.v1, legacy_id="rubi:compat:2")
        extra = dict(self.v1, id="variant", findings=["strengthened: excludes zero"],
                     conditions=[oma("relation1", "neq", omv("a"), {"kind":"OMI", "integer":0})])
        status, output = self.check([compat, self.v1, extra])
        self.assertEqual(status, 0, output)
        for counter in ("1 faithful", "1 release-faithful", "1 release-strengthened"):
            self.assertIn(counter, output)

    def test_unmapped_imaginary_unit_counts_as_a_difference(self):
        self.rule["result"] = "ImaginaryI"
        self.v1["replacement"] = self.checker.lam("x", omv("ImaginaryI"))
        self.save()
        self.pin = self.fingerprint()
        status, output = self.check([self.v1])
        self.assertEqual(status, 1)
        self.assertIn(self.key, output)
        self.assertIn("ImaginaryI", output)
        self.assertIn("1 different", output)
        self.assertIn("0 release-faithful", output)

    def test_unknown_release_cell_revision_or_forged_provenance(self):
        for row in [dict(self.v1, legacy_id=self.key[:-1] + "3"),
                    dict(self.v1, legacy_id=self.key.replace("rubi@", "rubi@0")),
                    dict(self.v1, provenance={"sources": [dict(self.source, revision="wrong")]}),
                    dict(self.v1, provenance={"sources": [dict(self.source, locator="other#2")]}),
                    dict(self.v1, provenance={"sources": []})]:
            with self.subTest(row=row):
                self.assertEqual(self.check([row])[0], 1)

    def test_release_cell_mutation_cannot_pass_even_if_the_v1_projection_matches(self):
        self.rule["result"] = 1
        self.save()
        row = dict(self.v1, replacement=lam({"kind":"OMI","integer":1}))
        status, output = self.check([row])
        self.assertEqual(status, 1)
        self.assertIn("fingerprint", output)

    def test_bad_release_metadata_or_duplicates_fail(self):
        self.doc["rules"].append(self.rule)
        self.save()
        self.assertEqual(self.check([self.v1])[0], 1)
        self.doc["rules"].pop()
        self.rule["provenance"]["sources"][0]["revision"] = "wrong"
        self.save()
        self.assertEqual(self.check([self.v1])[0], 1)

    def test_release_formula_and_guards_use_the_legacy_comparison(self):
        for row in [dict(self.v1, replacement=lam(omv("y"))),
                    dict(self.v1, independent=[{"variable":"y","of":"x"}]),
                    dict(self.v1, conditions=[oms("logic1","true")])]:
            self.assertEqual(self.check([row])[0], 1)


if __name__ == "__main__":
    unittest.main()
