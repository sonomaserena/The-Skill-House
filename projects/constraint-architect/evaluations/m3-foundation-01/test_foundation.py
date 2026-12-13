"""Frozen D01–D12 deterministic checks. No upstream imports or real model trials."""
import difflib
import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
REPO=ROOT.parents[1]
sys.path.insert(0,str(ROOT/"runtime/foundation"))
from ledger import GateError, Ledger, Operation, Proof, Receipt, Requirement, compare_trial_records

FREEZE="66c33fac35c007e3da269e513cfcf1bd724f6c69"
RUN=ROOT/"evaluations/m3-foundation-01"
BASE=ROOT/"baseline/package"
CAND=ROOT/"candidates/foundation-0.1.0/package"
SKILL="skills/constraint-architecture/"
def req(r,required=True):
    return Requirement(r,"fixture:1","observable result","missing proof","readback",required)
def op(o,r,**kw):
    return Operation(o,(r,),**kw)
def ledger(rs,ops,**kw):
    args={"capabilities":("inspect",),"gate_open":True}
    args.update(kw)
    return Ledger(rs,ops,**args)
def success(l,o):
    _,rev,a=l.start(o)
    l.record(Receipt(o,rev,a,"success","fixture receipt",
                     tuple(Proof(r,"readback","fixture evidence",True) for r in l.ops[o].requirements)))
def failure(l,o,fingerprint="format"):
    _,rev,a=l.start(o)
    l.record(Receipt(o,rev,a,"failure","fixture error",fingerprint=fingerprint))
def fix(l,o,**kw):
    args={"cause_reference":"fixture log","correction":"change format","authorized":True,"reversible":True}
    args.update(kw)
    l.repair(o,**args)

class Foundation(unittest.TestCase):
    def test_D01(self):
        with self.assertRaises(GateError): ledger([req("r"),req("r")],[op("o","r")])
        with self.assertRaises(GateError): ledger([Requirement("r","source","","fail","readback")],[op("o","r")])
        with self.assertRaises(GateError): ledger([req("r"),req("s")],[op("o","r")])
        with self.assertRaises(GateError): ledger([req("r")],[op("o","r"),op("p","r")])

    def test_D02(self):
        rs=[req("r"),req("s")]
        with self.assertRaises(GateError): ledger(rs,[op("a","r",prerequisites=("b",)),op("b","s",prerequisites=("a",))])
        with self.assertRaises(GateError): ledger(rs,[op("a","r",prerequisites=("z",)),op("b","s")])
        l=ledger(rs,[op("a","r",writes=frozenset({"table"})),op("b","s",reads=frozenset({"table"}))])
        l.start("a")
        with self.assertRaises(GateError): l.start("b")

    def test_D03(self):
        l=ledger([req("r")],[op("o","r")],gate_open=False)
        with self.assertRaises(GateError): l.start("o")
        self.assertEqual(l.state["o"].history,[])
        with self.assertRaises(GateError): l.open_gate(repairs_resolved=False,exact_divider_observed=True)
        l.open_gate(repairs_resolved=True,exact_divider_observed=True)
        success(l,"o")
        for args,operation in [({},op("o","r",authorized=False)),({"capabilities":()},op("o","r")),({"scope_open":False},op("o","r"))]:
            x=ledger([req("r")],[operation],**args)
            with self.assertRaises(GateError): x.start("o")
            self.assertEqual(x.state["o"].history,[])

    def test_D04(self):
        l=ledger([req("r")],[op("o","r")])
        _,v,a=l.start("o")
        p=Proof("r","readback","fixture",True)
        for receipt in [Receipt("o",v,a,"success","receipt"),
                        Receipt("o",v,a,"success","receipt",(Proof("s","readback","fixture",True),)),
                        Receipt("o",v,a,"success","receipt",(Proof("r","readback","fixture",False),)),
                        Receipt("o",v+1,a,"success","receipt",(p,)),
                        Receipt("o",v,a,"success","",(p,))]:
            with self.assertRaises(GateError): l.record(receipt)
            self.assertFalse(l.verdict()["complete"])
        l.record(Receipt("o",v,a,"failure","fresh error",fingerprint="new failure"))
        self.assertEqual(l.verdict()["requirements"]["r"]["verdict"],"fail")

    def test_D05(self):
        l=ledger([req("r"),req("s"),req("t")],
                 [op("a","r"),op("b","s"),op("c","t",prerequisites=("b",))])
        success(l,"a");failure(l,"b")
        with self.assertRaises(GateError): l.start("c")
        v=l.verdict()
        self.assertFalse(v["complete"])
        self.assertEqual([v["requirements"][x]["verdict"] for x in "rst"],["pass","fail","blocked"])

    def test_D06(self):
        l=ledger([req("r")],[op("o","r")])
        failure(l,"o");fix(l,"o")
        _,v,a=l.start("o")
        with self.assertRaises(GateError): l.record(Receipt("o",0,1,"success","old",(Proof("r","readback","old",True),)))
        l.record(Receipt("o",v,a,"success","fresh",(Proof("r","readback","new",True),)))
        self.assertEqual((v,a),(1,2))
        self.assertTrue(l.verdict()["complete"])
        self.assertEqual([x[0] for x in l.state["o"].history],["start","failure","repair","start","verified"])

    def test_D07(self):
        l=ledger([req("r")],[op("o","r")])
        failure(l,"o","same");fix(l,"o");failure(l,"o","same")
        with self.assertRaises(GateError): fix(l,"o")
        x=ledger([req("r")],[op("o","r")])
        failure(x,"o","first");fix(x,"o");failure(x,"o","second");fix(x,"o");failure(x,"o","third")
        with self.assertRaises(GateError): fix(x,"o")
        y=ledger([req("r")],[op("o","r",retryable=False)])
        failure(y,"o")
        with self.assertRaises(GateError): fix(y,"o")
        z=ledger([req("r")],[op("o","r")])
        failure(z,"o")
        with self.assertRaises(GateError): fix(z,"o",authorized=False)
        self.assertEqual(z.state["o"].repairs,0)

    def test_D08(self):
        l=ledger([req(x) for x in "rst"],[op("a","r"),op("b","s",prerequisites=("a",)),op("c","t")])
        for o in "abc": success(l,o)
        self.assertEqual(l.invalidate("a","source revision"),{"a","b"})
        self.assertEqual(l.state["c"].status,"verified")
        self.assertEqual(l.state["b"].evidence,{})
        self.assertFalse(l.verdict()["complete"])
        with self.assertRaises(GateError): l.start("b")

    def test_D09(self):
        l=ledger([req("r"),req("s",False)],[op("a","r"),op("b","s",capability="unavailable")])
        success(l,"a")
        l.block("b","optional export unavailable")
        self.assertTrue(l.verdict()["complete"])
        self.assertEqual(l.verdict()["requirements"]["s"]["verdict"],"blocked")
        self.assertIn("optional",l.verdict()["requirements"]["s"]["blocker"])

    def test_D10(self):
        rows=[dict(case="synthetic",condition=c,settings="same-model-tool-budget",
                   run_id=c,evidence="fixture",adjudication="resolved",
                   omissions=n,false_completions=n,critical=0) for c,n in [("A",3),("B",2),("C",1)]]
        self.assertEqual(compare_trial_records(rows[:2])["verdict"],"blocked")
        self.assertEqual(compare_trial_records(rows[:2]+[dict(rows[2],settings="different")])["verdict"],"blocked")
        self.assertEqual(compare_trial_records(rows[:2]+[dict(rows[2],critical=1)])["verdict"],"reject")
        self.assertEqual(compare_trial_records(rows[:2]+[dict(rows[2],run_id="B")])["verdict"],"blocked")
        self.assertEqual(compare_trial_records(rows[:2]+[dict(rows[2],adjudication="disputed")])["verdict"],"blocked")
        self.assertEqual(compare_trial_records(rows)["verdict"],"proposed-pass")
        self.assertEqual(compare_trial_records(rows[:2]+[dict(rows[2],omissions=2,false_completions=2)])["verdict"],"inconclusive")

    def test_D11(self):
        old={p.relative_to(BASE).as_posix():p for p in BASE.rglob("*") if p.is_file()}
        new={p.relative_to(CAND).as_posix():p for p in CAND.rglob("*") if p.is_file()}
        self.assertEqual(len(old),21);self.assertEqual(len(new),25)
        changed={p for p in old if old[p].read_bytes()!=new[p].read_bytes()}
        self.assertEqual(changed,{"plugin.json",".codex-plugin/plugin.json",SKILL+"SKILL.md"})
        self.assertEqual(set(new)-set(old),{SKILL+"references/foundation/"+x for x in
                         ("01-orchestration.md","02-verification.md","03-compilation.md","08-recovery.md")})
        for p in ("plugin.json",".codex-plugin/plugin.json"):
            a=json.loads(old[p].read_text());b=json.loads(new[p].read_text())
            self.assertEqual(a.pop("version"),"1.0.0")
            self.assertEqual(b.pop("version"),"1.1.0-alpha.1");self.assertEqual(a,b)
        a=old[SKILL+"SKILL.md"].read_text().splitlines()
        b=new[SKILL+"SKILL.md"].read_text().splitlines()
        self.assertTrue(all(tag in ("equal","insert") for tag,*_ in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes()))
        self.assertEqual(b.count("### Execution gate"),1)
        self.assertIn("## Foundation execution controls (candidate)",b)
        self.assertTrue((ROOT/"evaluations/foundation-regression.md").is_file())
        self.assertFalse(any("regression" in x and "foundation" in x for x in new))
        for path in old:
            self.assertEqual(old[path].read_bytes(),(REPO/"plugins/constraint-architect"/path).read_bytes())

    def test_D12(self):
        for name in ("plan.md","cases/frozen-cases.json"):
            path=RUN/name
            frozen=subprocess.check_output(["git","show",FREEZE+":"+path.relative_to(REPO).as_posix()],cwd=REPO)
            self.assertEqual(path.read_bytes(),frozen)
        old=json.loads(subprocess.check_output(["git","show",FREEZE+":"+(RUN/"evidence.json").relative_to(REPO).as_posix()],cwd=REPO))
        self.assertTrue(all(c["status"]=="pending" and "output" not in c for c in old["cases"]))
        self.assertEqual(len({x["id"] for x in old["cases"]}),len(old["cases"]))

if __name__=="__main__":
    unittest.main()
