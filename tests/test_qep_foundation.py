"""M0 contract checks; synthetic records only."""
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1] / "qualification"
SCHEMA = json.loads((ROOT / "schemas/registry.schema.json").read_text())
WEIGHTS = {"functional_effectiveness":20,"instruction_architecture":15,"reliability_error_handling":15,"demonstrated_added_value":15,"efficiency_resource_consumption":10,"adaptability_judgment":10,"integration_interoperability":5,"security_permission_boundaries":5,"maintainability_documentation":5}
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())

class QEPFoundationTests(unittest.TestCase):
    def test_schema_and_rubric(self):
        Draft202012Validator.check_schema(SCHEMA)
        self.assertEqual(sum(WEIGHTS.values()), 100)
        rubric = (ROOT / "standards/qualification-rubric.md").read_text()
        for name, weight in WEIGHTS.items():
            self.assertIn(f"| {name} | {weight} |", rubric)
        for band in ("95–100", "85–94", "75–84", "60–74", "0–59"):
            self.assertIn(band, rubric)
        self.assertEqual(set(SCHEMA["$defs"]["case"]["properties"]["ratings"]["anyOf"][0]["properties"]), set(WEIGHTS))

    def test_documentation(self):
        repo = ROOT.parent
        for path in ROOT.rglob("*.md"):
            with self.subTest(path=path.name):
                text = path.read_text()
                for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                    if "://" not in link and not link.startswith("#"):
                        self.assertTrue((path.parent / link.split("#")[0]).exists(), link)
                subprocess.run([sys.executable, "-I", str(repo / "skills/clean-markdown/scripts/validate_md.py"), str(path)], check=True)

    def test_release_identity(self):
        release = dict(kind="release", id="synthetic-release", created_at="2026-12-14T00:00:00Z",
                       artifact_id="synthetic-artifact", immutable_release_id="immutable-example",
                       content_sha256=None, version_label="1.0", source_snapshot_ref=None,
                       observed_at="2026-12-14T00:00:00Z")
        self.assertTrue(VALIDATOR.is_valid(release))
        release["immutable_release_id"] = None
        self.assertFalse(VALIDATOR.is_valid(release))
        release["content_sha256"] = "a" * 64
        self.assertTrue(VALIDATOR.is_valid(release))

    def test_qualification_gate(self):
        case = dict(kind="case", id="synthetic-case", created_at="2026-12-14T00:00:00Z",
                    release_id="synthetic-release", standard_version="1.0", sequence=1,
                    prior_case_id=None, profile="standalone_skill", state="qualified",
                    ratings={k: dict(rating=5, evidence_ids=["synthetic-evidence"], rationale="example") for k in WEIGHTS},
                    score=100, classification="distinguished", critical_failure=False,
                    missing_evidence=[], assessor_id="synthetic-assessor", independent_assessment=True,
                    finding_ids=[], disposition="eligible", updated_at="2026-12-14T00:00:00Z")
        self.assertTrue(VALIDATOR.is_valid(case))
        for field, bad in (("score", 84), ("critical_failure", True), ("independent_assessment", False),
                           ("missing_evidence", ["missing"]), ("ratings", None)):
            self.assertFalse(VALIDATOR.is_valid(dict(case, **{field: bad})), field)
        case["ratings"]["functional_effectiveness"] = dict(rating=None, evidence_ids=[], rationale="missing")
        self.assertFalse(VALIDATOR.is_valid(case))
        case.update(state="blocked", score=None, classification=None, missing_evidence=["core"], disposition="blocked")
        self.assertTrue(VALIDATOR.is_valid(case))

if __name__ == "__main__":
    unittest.main()
