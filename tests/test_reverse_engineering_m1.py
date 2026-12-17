"""Bounded synthetic M1 demonstration; no network or model calls."""
import hashlib
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "evaluations" / "reverse-engineering" / "m1"
TARGET = PILOT / "fixture.py"
CASES = (
    (39, False, False, 7),
    (40, True, False, 0),
    (39, True, False, 7),
    (50, False, False, 0),
    (40, True, True, 4),
    (49, False, True, 11),
)


def supports_member_threshold(raw, pin, first, last):
    """Fixture-specific evidence assertion; not a general entailment checker."""
    if hashlib.sha256(raw).hexdigest() != pin:
        return False
    lines = raw.decode("utf-8").splitlines()
    if not 1 <= first <= last <= len(lines):
        return False
    return "member and subtotal >= 40" in "\n".join(lines[first - 1:last])


def resolve_member_threshold(raw, pin, initial, corrections):
    """Keep the failed citation; permit at most one corrected span."""
    attempted = [initial]
    if supports_member_threshold(raw, pin, *initial):
        return "supported", attempted
    for span in corrections[:1]:
        attempted.append(span)
        if supports_member_threshold(raw, pin, *span):
            return "supported", attempted
    return "unresolved", attempted


class ReverseEngineeringM1(unittest.TestCase):
    def test_expected_behavior_and_reconstruction(self):
        original = runpy.run_path(str(TARGET))["delivery"]
        reconstructed = runpy.run_path(str(PILOT / "reconstruction.py"))["delivery"]
        for subtotal, member, remote, expected in CASES:
            with self.subTest(subtotal=subtotal, member=member, remote=remote):
                self.assertEqual(original(subtotal, member, remote), expected)
                self.assertEqual(reconstructed(subtotal, member, remote), expected)

    def test_negative_subtotal(self):
        for name in ("fixture.py", "reconstruction.py"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                runpy.run_path(str(PILOT / name))["delivery"](-1)

    def test_matching_pin_wrong_span_and_correction(self):
        raw = TARGET.read_bytes()
        pin = hashlib.sha256(raw).hexdigest()
        self.assertFalse(supports_member_threshold(raw, pin, 4, 5))
        self.assertEqual(resolve_member_threshold(raw, pin, (4, 5), [(7, 8)]),
                         ("supported", [(4, 5), (7, 8)]))

    def test_failed_correction_remains_unresolved(self):
        raw = TARGET.read_bytes()
        pin = hashlib.sha256(raw).hexdigest()
        self.assertEqual(resolve_member_threshold(raw, pin, (4, 5), [(9, 10), (7, 8)]),
                         ("unresolved", [(4, 5), (9, 10)]))

    def test_bad_pin_and_range(self):
        raw = TARGET.read_bytes()
        pin = hashlib.sha256(raw).hexdigest()
        self.assertFalse(supports_member_threshold(raw + b"\n", pin, 7, 8))
        self.assertFalse(supports_member_threshold(raw, pin, 0, 100))


if __name__ == "__main__":
    unittest.main()
