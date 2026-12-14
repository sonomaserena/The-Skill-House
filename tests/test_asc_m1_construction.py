"""M1 engineering fixtures; no model calls, native install or QEP actions."""
import contextlib
import copy
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
import zipfile

from scripts.asc import construction as asc
from scripts import validate as house

ROOT = Path(__file__).resolve().parents[1]
M0 = "7b6e45cde8c08585eb2e49b24a8589df0eb03330"


def request(target="generic"):
    r = {"intent":{"schema_version":1,"kind":"intent_contract","id":"meeting-notes","source_refs":[],
                   "purpose":"Format recurring meeting notes","inputs":["notes"],"outputs":["three bullets"],
                   "scope":"build authored skill","intervention":"create","protected":["labels"],
                   "allowed_changes":["new files"],"assumptions":[],"unresolved_essentials":[],
                   "mode":"rapid","acceptance_ids":["E07","P05"]},
         "name":"meeting-notes","version":"0.1.0","target":target,
         "description":"Format recurring meeting notes into three labeled bullets.",
         "body":"# Meeting notes\n\nReturn three bullets labeled Decisions, Actions, and Questions. Preserve the supplied facts.",
         "resources":[],"dependencies":{"python":{},"executables":{}},"license_notices":[]}
    if target == "codex":
        r["interface"] = {"display_name":"Meeting Notes","short_description":"Format recurring meeting notes clearly",
                          "default_prompt":"Use $meeting-notes to format my notes."}
    return r


class M1(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "source"
        self.source.mkdir()

    def add(self, r, path, data, license="first-party", notices=None):
        p = self.source / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        r["resources"].append({"path":path,"sha256":asc.digest(data),"role":"named fixture resource",
            "load_when":"when needed for the authored procedure","source":"synthetic first-party fixture",
            "license":license,"notice_paths":notices or []})
        return r

    def rich(self, target="codex"):
        r = request(target)
        r["body"] += "\n\nRead [format rules](references/format.md) when notes are ambiguous. Use [normalizer](scripts/normalize.py) for exact whitespace normalization."
        self.add(r,"references/format.md",b"# Format\n\nRetain decisions and questions.\n")
        self.add(r,"scripts/normalize.py",b"import re\n\ndef normalize(s):\n    return re.sub(r' +', ' ', s)\n")
        self.add(r,"assets/icon.svg",b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><circle cx="5" cy="5" r="4"/></svg>')
        if target == "codex":
            r["interface"]["icon_small"] = "./assets/icon.svg"
        return r

    def build(self, r, output="one"):
        return asc.build(r,self.source,self.root/output)

    def rejected(self, r):
        with self.assertRaises(asc.Rejected):
            self.build(r)
        self.assertFalse((self.root/"one").exists())

    def test_minimal_twice_and_target_archives(self):
        for target in asc.TARGETS:
            with self.subTest(target=target):
                r=request(target)
                a=self.build(r,target+"-a")
                b=self.build(r,target+"-b")
                fa,ma=asc.verify_workspace(r,a)
                fb,mb=asc.verify_workspace(r,b)
                self.assertEqual(fa,fb)
                self.assertEqual(ma,mb)
                self.assertEqual(set(fa),{"SKILL.md","agents/openai.yaml"} if target=="codex" else {"SKILL.md"})
                with contextlib.redirect_stdout(io.StringIO()):
                    pa=asc.package(r,a,self.root/(target+"-a"+asc.TARGETS[target]))
                    pb=asc.package(r,b,self.root/(target+"-b"+asc.TARGETS[target]))
                self.assertEqual(pa,pb)
                self.assertFalse(pa["installed"])
                with zipfile.ZipFile(self.root/(target+"-a"+asc.TARGETS[target])) as z:
                    self.assertEqual(set(z.namelist()),{"meeting-notes/"+x for x in fa})
                print("M1 minimal",target,ma["content_hash"],pa["archive_sha256"])

    def test_resource_rich_twice_and_metadata(self):
        r=self.rich()
        a=self.build(r)
        b=self.build(r,"two")
        fa,ma=asc.verify_workspace(r,a)
        fb,mb=asc.verify_workspace(r,b)
        self.assertEqual(fa,fb)
        self.assertEqual(ma,mb)
        self.assertEqual(len(fa),5)
        self.assertEqual(asc.yaml_read(fa["agents/openai.yaml"].decode())["interface"],r["interface"])
        self.assertEqual(fa["references/format.md"],(self.source/"references/format.md").read_bytes())
        with contextlib.redirect_stdout(io.StringIO()):
            pa=asc.package(r,a,self.root/"one.zip")
            pb=asc.package(r,b,self.root/"two.zip")
        self.assertEqual(pa,pb)
        print("M1 resource-rich",ma["content_hash"],pa["archive_sha256"])

    def test_bad_slug_body_description_scope_and_placeholders(self):
        for field,value in [("name","../escape"),("name","Bad-Name"),("name","bad--name"),("description"," "),
                            ("description","<bad>"),("description","x"*1025),("body"," "),("body","# Draft\n\nTODO finish")]:
            with self.subTest(field=field,value=value[:20]):
                r=request();r[field]=value;self.rejected(r)
        r=request();r["intent"]["unresolved_essentials"]=["source"];self.rejected(r)
        r=request();r["intent"]["intervention"]="evaluate_only";self.rejected(r)
        r=request();r["frontmatter"]={"permissions":"all"};self.rejected(r)
        r=request();r["frontmatter"]={"allowed-tools":"network"};self.rejected(r)

    def test_yaml_and_unresolved_links(self):
        for raw in ["---\nname: [\n---\nbody\n","---\nname: a\nname: b\n---\nbody\n",
                    "---\nname: &a foo\ndescription: *a\n---\nbody\n"]:
            with self.subTest(raw=raw):
                with self.assertRaises(asc.Rejected):
                    asc.front(raw.encode())
        for link in ["references/missing.md","../escape.md","%2e%2e/escape.md","file:///etc/passwd","//host/path"]:
            r=request();r["body"]+="\n\n[read]("+link+")";self.rejected(r)
        r=request();r["body"]+="\n\n[read][ref]\n\n[ref]: references/no.md";self.rejected(r)

    def test_traversal_collisions_and_path_aliases(self):
        for path in ["../escape","assets/../escape","/etc/passwd","assets\\x","assets//x","assets/CON.txt","assets/.env","assets/x."]:
            with self.subTest(path=path):
                with self.assertRaises(asc.Rejected):
                    asc.safe_rel(path)
        for paths in [["assets/A.txt","assets/a.txt"],["assets/A/x","assets/a/y"],["assets/x","assets/x/y"],["assets/x","assets/x"]]:
            with self.assertRaises(asc.Rejected):
                asc.collision_check(paths)
        r=request()
        self.add(r,"assets/a.txt",b"x")
        r["resources"].append(dict(r["resources"][0],path="assets/A.txt"))
        self.rejected(r)

    def test_missing_dependencies_and_invalid_script(self):
        for data in [b"import fictional_asc_missing_module\n",b"def bad(:\n",b"__import__('mystery')\n"]:
            r=request();self.add(r,"scripts/helper.py",data);self.rejected(r)
        r=request();r["dependencies"]["python"]["fictional_module"]={"distribution":"asc-fixture-nonexistent-371","version":"1.0"}
        self.rejected(r)
        r=request();r["dependencies"]["executables"]["asc-fixture-nonexistent-tool"]="needed";self.rejected(r)

    def test_secret_and_resource_hash_notice_checks(self):
        r=request();r["body"]+="\n\npassword = YOUR_PASSWORD";self.rejected(r)
        r=request();self.add(r,"assets/example.txt",("sk-"+"A"*32).encode());self.rejected(r)
        r=request();self.add(r,"assets/example.txt",b"x");(self.source/"assets/example.txt").write_bytes(b"y");self.rejected(r)
        r=request();self.add(r,"assets/example.txt",b"x",license="MIT");self.rejected(r)
        r=request();self.add(r,"assets/example.txt",b"x",license="MIT",notices=["LICENSE"]);self.rejected(r)
        self.add(r,"LICENSE",b"Synthetic license notice for fixture only.\n")
        r["license_notices"]=["LICENSE"]
        w=self.build(r);self.assertEqual(asc.verify_workspace(r,w)[1]["license_notices"],["LICENSE"])

    def test_symlink_hardlink_and_no_overwrite(self):
        r=request();self.add(r,"assets/example.txt",b"x")
        p=self.source/"assets/example.txt";p.unlink();p.symlink_to(self.root/"outside")
        self.rejected(r)
        p.unlink();outside=self.root/"outside";outside.write_bytes(b"x")
        import os
        os.link(outside,p)
        self.rejected(r)
        p.unlink();p.write_bytes(b"x")
        w=self.build(r)
        with self.assertRaises(asc.Rejected): self.build(r)
        self.assertEqual(asc.verify_workspace(r,w)[0]["assets/example.txt"],b"x")

    def test_metadata_validation_and_unsupported_targets(self):
        for k,v in [("unknown","x"),("short_description","short"),("brand_color","red"),
                    ("default_prompt","No invocation"),("icon_large","../outside.svg")]:
            r=request("codex");r["interface"][k]=v;self.rejected(r)
        r=request();r["target"]="chatgpt";self.rejected(r)
        for target in asc.TARGETS:
            self.assertNotIn("execute_case",asc.capabilities(target)["operations"])
            self.assertEqual(asc.unsupported(target,"observe_activation")["status"],"unsupported")

    def test_tamper_manifest_and_membership(self):
        r=request();w=self.build(r)
        m=w/"candidate-manifest.json";old=m.read_bytes()
        d=json.loads(old);d["content_hash"]="a"*64;m.write_bytes(asc.canonical(d))
        with self.assertRaises(asc.Rejected):asc.verify_workspace(r,w)
        m.write_bytes(old)
        p=w/r["name"]/"extra.txt";p.write_text("extra")
        with self.assertRaises(asc.Rejected):asc.verify_workspace(r,w)
        p.unlink();(w/r["name"]/"references").mkdir()
        with self.assertRaises(asc.Rejected):asc.verify_workspace(r,w)

    def test_hostile_archive_rejected(self):
        r=request();w=self.build(r);files,_=asc.verify_workspace(r,w)
        for name in ["../escape","meeting-notes/extra.txt","meeting-notes/skill.md"]:
            p=self.root/"bad.zip"
            with zipfile.ZipFile(p,"w") as z:
                z.writestr(name,b"x")
            with self.assertRaises(asc.Rejected):asc.verify_archive(p,r["name"],files)
        p=self.root/"symlink.zip"
        i=zipfile.ZipInfo("meeting-notes/SKILL.md");i.external_attr=(0o120777<<16)
        with zipfile.ZipFile(p,"w") as z:z.writestr(i,files["SKILL.md"])
        with self.assertRaises(asc.Rejected):asc.verify_archive(p,r["name"],files)

    def test_description_only_preserves_bytes_and_identity(self):
        r=self.rich();w=self.build(r);old,manifest=asc.verify_workspace(r,w)
        revised=copy.deepcopy(r)
        revised["intent"]["intervention"]="scoped_repair";revised["intent"]["allowed_changes"]=["description"]
        revised["intent"]["scope"]="description only";revised["parent_release"]=manifest["content_hash"]
        revised["description"]="Use for recurring meeting notes with three labeled sections."
        out=asc.repair_description(revised,w/r["name"],self.root/"repair")
        new,_=asc.verify_workspace(revised,out)
        self.assertEqual(set(old),set(new))
        for p in old:
            if p!="SKILL.md":self.assertEqual(old[p],new[p])
        self.assertEqual(asc.front(old["SKILL.md"])[1],asc.front(new["SKILL.md"])[1])
        self.assertEqual(asc.verify_workspace(r,w)[0],old)
        revised["body"]+="\nUnapproved change"
        with self.assertRaises(asc.Rejected):asc.repair_description(revised,w/r["name"],self.root/"bad-repair")

    def test_original_assets_and_evidence_checker_preserved(self):
        # Historic baseline remains inspectable when a future authorized milestone changes live files.
        tree=subprocess.check_output(["git","rev-parse",f"{M0}:skills/adaptive-skill-creator"],cwd=ROOT).decode().strip()
        self.assertEqual(tree,"9def44f87fb83e608daf19b12a37d97ff0b2bebf")
        checker=self.root/"check_evidence.py"
        checker.write_bytes(subprocess.check_output(["git","show",f"{M0}:skills/adaptive-skill-creator/scripts/check_evidence.py"],cwd=ROOT))
        p=self.root/"evidence.json"
        p.write_text(json.dumps({"schema_version":1,"run":"m1-compat","cases":[{"id":"pending","level":"execution","status":"pending","method":"not run","observation":"No model runner"}]}))
        result=subprocess.run(["python3","-I",str(checker),str(p)],capture_output=True)
        self.assertEqual(result.returncode,2)
        p.write_text("{}")
        self.assertEqual(subprocess.run(["python3","-I",str(checker),str(p)],capture_output=True).returncode,1)

    def test_destination_isolation_and_active_assets(self):
        r=request()
        with self.assertRaises(asc.Rejected): asc.build(r,self.source,self.source/"inside")
        with self.assertRaises(asc.Rejected): asc.new_destination(ROOT/"skills"/"new")
        w=self.build(r)
        with self.assertRaises(asc.Rejected): asc.package(r,w,w/"inside.zip")
        r["intent"]["intervention"]="scoped_repair";r["intent"]["allowed_changes"]=["description"]
        r["parent_release"]=asc.verify_workspace(request(),w)[1]["content_hash"]
        with self.assertRaises(asc.Rejected): asc.repair_description(r,w/r["name"],w/r["name"]/"inside")
        r=request()
        self.add(r,"assets/active.svg",b'<svg xmlns="http://www.w3.org/2000/svg"><script>bad()</script></svg>')
        with self.assertRaises(asc.Rejected): self.build(r,"unsafe-svg")
        r=request();self.add(r,"assets/nested.zip",b"archive")
        with self.assertRaises(asc.Rejected): self.build(r,"unsafe-archive")

    def test_cli_local_and_no_install(self):
        p=self.root/"request.json";p.write_bytes(asc.canonical(request()))
        cmd=["python3","-m","scripts.asc.construction"]
        for args in [["build",str(p),str(self.source),str(self.root/"cli")],
                     ["validate",str(p),str(self.root/"cli")],
                     ["package",str(p),str(self.root/"cli"),str(self.root/"cli.zip")],
                     ["probe","generic"]]:
            run=subprocess.run(cmd+args,cwd=ROOT,capture_output=True)
            self.assertEqual(run.returncode,0,run.stderr)
            record=json.loads(run.stdout)
            asc.contract(record,"adapter_capabilities" if args[0]=="probe" else "adapter_result")
        run=subprocess.run(cmd+["execute_case","generic"],cwd=ROOT,capture_output=True)
        self.assertEqual(run.returncode,2)
        self.assertEqual(json.loads(run.stdout)["status"],"unsupported")
        self.assertNotEqual(subprocess.run(cmd+["install","generic"],cwd=ROOT,capture_output=True).returncode,0)


if __name__=="__main__":
    unittest.main()
