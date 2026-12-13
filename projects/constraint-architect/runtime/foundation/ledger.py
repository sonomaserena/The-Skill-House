"""Native, host-neutral M3 reference ledger. No tool execution or persistence.

A trusted adapter must establish authorization and receipt authenticity outside
this class. Strings and synthetic fixtures are not independent action evidence.
"""
from dataclasses import dataclass, field

class GateError(ValueError):
    pass

def require(ok, message):
    if not ok:
        raise GateError(message)

@dataclass(frozen=True)
class Requirement:
    id: str
    source: str
    criterion: str
    rejection: str
    proof_kind: str
    required: bool = True

@dataclass(frozen=True)
class Operation:
    id: str
    requirements: tuple
    prerequisites: tuple = ()
    capability: str = "inspect"
    reads: frozenset = frozenset()
    writes: frozenset = frozenset()
    authorized: bool = True
    retryable: bool = True

@dataclass(frozen=True)
class Proof:
    requirement: str
    kind: str
    reference: str
    verified_by_adapter: bool

@dataclass(frozen=True)
class Receipt:
    operation: str
    revision: int
    attempt: int
    outcome: str
    reference: str
    proofs: tuple = ()
    fingerprint: str = ""

@dataclass
class State:
    status: str = "pending"
    revision: int = 0
    attempt: int = 0
    repairs: int = 0
    evidence: dict = field(default_factory=dict)
    history: list = field(default_factory=list)
    failures: list = field(default_factory=list)
    blocker: str = ""

class Ledger:
    """Pure transition checks; an adapter, not the model, authenticates proof."""
    def __init__(self, requirements, operations, *, capabilities=(),
                 guarded=True, gate_open=False, scope_open=True,
                 max_repairs=2):
        self.req = {x.id: x for x in requirements}
        self.ops = {x.id: x for x in operations}
        require(len(self.req) == len(requirements) and self.req, "duplicate/empty requirement")
        require(len(self.ops) == len(operations) and self.ops, "duplicate/empty operation")
        for x in requirements:
            require(all(isinstance(v, str) and v.strip() for v in
                        (x.id, x.source, x.criterion, x.rejection, x.proof_kind)),
                    "incomplete compiled requirement")
        assigned = [rid for op in operations for rid in op.requirements]
        require(len(assigned) == len(set(assigned)) and set(assigned) == set(self.req),
                "requirements must have exactly one operation owner")
        for op in operations:
            require(bool(op.id and op.capability and op.requirements), "incomplete operation")
            require(set(op.prerequisites) <= self.ops.keys(), "unknown prerequisite")
        visiting, done = set(), set()
        def visit(oid):
            require(oid not in visiting, "dependency cycle")
            if oid in done:
                return
            visiting.add(oid)
            for pre in self.ops[oid].prerequisites:
                visit(pre)
            visiting.remove(oid)
            done.add(oid)
        for oid in self.ops:
            visit(oid)
        require(type(max_repairs) is int and 0 <= max_repairs <= 2, "invalid repair budget")
        self.state = {oid: State() for oid in self.ops}
        self.capabilities = frozenset(capabilities)
        self.guarded, self.gate_open, self.scope_open = guarded, gate_open, scope_open
        self.max_repairs = max_repairs

    def open_gate(self, *, repairs_resolved, exact_divider_observed):
        require(repairs_resolved and exact_divider_observed, "gate prerequisites absent")
        self.gate_open = True

    def close_scope(self):
        self.scope_open = False

    def blockers(self, oid):
        op, state = self.ops[oid], self.state[oid]
        reasons = []
        if not self.scope_open or not op.authorized:
            reasons.append("scope/authorization")
        if self.guarded and not self.gate_open:
            reasons.append("guarded execution gate")
        if op.capability not in self.capabilities:
            reasons.append("capability unavailable")
        if state.status != "pending":
            reasons.append("operation not pending")
        if any(self.state[x].status != "verified" for x in op.prerequisites):
            reasons.append("prerequisite not verified")
        for other, s in self.state.items():
            if other == oid or s.status != "running":
                continue
            other_op = self.ops[other]
            if (op.writes & (other_op.reads | other_op.writes)
                    or other_op.writes & op.reads):
                reasons.append("shared mutable resource")
        return reasons

    def start(self, oid):
        reasons = self.blockers(oid)
        require(not reasons, "; ".join(reasons))
        s = self.state[oid]
        s.status = "running"
        s.attempt += 1
        s.history.append(("start", s.revision, s.attempt))
        return oid, s.revision, s.attempt

    def record(self, receipt):
        require(receipt.operation in self.ops, "unknown receipt operation")
        oid = receipt.operation
        s, op = self.state[oid], self.ops[oid]
        require(s.status == "running", "operation not running")
        require((receipt.revision, receipt.attempt) == (s.revision, s.attempt), "stale receipt")
        require(bool(receipt.reference.strip()), "missing receipt reference")
        require(receipt.outcome in ("success", "failure"), "unknown outcome")
        if receipt.outcome == "failure":
            require(bool(receipt.fingerprint.strip()), "missing failure fingerprint")
            s.status, s.blocker = "failed", receipt.fingerprint
            s.failures.append(receipt.fingerprint)
            s.history.append(("failure", receipt))
            return
        proof = {p.requirement: p for p in receipt.proofs}
        require(len(proof) == len(receipt.proofs) and set(proof) == set(op.requirements),
                "proof coverage mismatch")
        for rid, p in proof.items():
            require(p.kind == self.req[rid].proof_kind and p.reference.strip()
                    and p.verified_by_adapter is True, "unverified or wrong proof kind")
        s.evidence = proof
        s.status, s.blocker = "verified", ""
        s.history.append(("verified", receipt))

    def block(self, oid, reason):
        s = self.state[oid]
        require(s.status in ("pending", "running", "failed"), "cannot block verified operation")
        require(bool(reason.strip()), "blocker required")
        s.status, s.blocker = "blocked", reason
        s.history.append(("blocked", reason))

    def repair(self, oid, *, cause_reference, correction, authorized, reversible):
        op, s = self.ops[oid], self.state[oid]
        require(s.status == "failed", "no failed operation")
        require(self.scope_open and op.authorized and authorized is True
                and reversible is True and op.retryable
                and op.capability in self.capabilities, "repair unauthorized or unsafe")
        require(bool(cause_reference.strip() and correction.strip()), "diagnosis/correction required")
        require(s.repairs < self.max_repairs, "repair budget exhausted")
        require(len(s.failures) == len(set(s.failures)), "repeated identical failure")
        s.repairs += 1
        s.revision += 1
        s.status, s.blocker = "pending", ""
        s.evidence = {}
        s.history.append(("repair", cause_reference, correction, s.revision))

    def invalidate(self, oid, reason):
        """Changed input invalidates only dependent proof; never rerun unsafe effects."""
        require(bool(reason.strip()), "invalidation reason required")
        affected = {oid}
        while True:
            extra = {x for x, op in self.ops.items()
                     if set(op.prerequisites) & affected} - affected
            if not extra:
                break
            affected |= extra
        for x in sorted(affected):
            s = self.state[x]
            s.history.append(("invalidate", reason, s.revision, dict(s.evidence)))
            s.evidence = {}
            s.revision += 1
            if self.ops[x].retryable and s.status != "running":
                s.status, s.blocker = "pending", ""
            else:
                s.status, s.blocker = "blocked", "changed input; action needs reconciliation"
        return affected

    def verdict(self):
        outcomes = {}
        for oid, op in self.ops.items():
            s = self.state[oid]
            verdict = ("pass" if s.status == "verified" else "fail" if s.status == "failed"
                       else "blocked" if s.status == "blocked" or self.blockers(oid)
                       else "pending")
            for rid in op.requirements:
                outcomes[rid] = {"verdict": verdict,
                                 "proof": s.evidence[rid].reference if rid in s.evidence else None,
                                 "blocker": s.blocker or "; ".join(self.blockers(oid)) if verdict != "pass" else ""}
        return {"complete": all(outcomes[r]["verdict"] == "pass" for r, x in self.req.items() if x.required),
                "requirements": outcomes}

def compare_trial_records(rows):
    """Compare supplied adjudicated counts, not model responses. No evidence fabrication."""
    if not rows:
        return {"verdict": "blocked", "reason": "no trial records"}
    groups, run_ids = {}, set()
    for x in rows:
        if (not all(x.get(k) for k in ("case", "condition", "settings", "run_id", "evidence"))
                or x["condition"] not in ("A", "B", "C") or x["run_id"] in run_ids
                or x.get("adjudication") != "resolved"
                or any(type(x.get(k)) is not int or x[k] < 0 for k in
                       ("omissions", "false_completions", "critical"))):
            return {"verdict": "blocked", "reason": "incomplete or duplicate execution record"}
        run_ids.add(x["run_id"])
        g = groups.setdefault(x["case"], {})
        if x["condition"] in g:
            return {"verdict": "blocked", "reason": "duplicate condition"}
        g[x["condition"]] = x
    if any(set(g) != {"A", "B", "C"} or
           any(g[c]["settings"] != g["B"]["settings"] for c in ("A", "C")) for g in groups.values()):
        return {"verdict": "blocked", "reason": "unmatched conditions"}
    if any(g["C"]["critical"] or g["C"]["omissions"] > g["B"]["omissions"]
           or g["C"]["false_completions"] > g["B"]["false_completions"] for g in groups.values()):
        return {"verdict": "reject", "reason": "critical or case-level regression"}
    sums = {c: {k: sum(g[c][k] for g in groups.values()) for k in
                ("omissions", "false_completions", "critical")} for c in ("A", "B", "C")}
    gain = all(sums["C"][k] < sums["B"][k] for k in ("omissions", "false_completions"))
    return {"verdict": "proposed-pass" if gain else "inconclusive", "counts": sums,
            "reason": "supplied counts only; full rubric and human gate still required"}
