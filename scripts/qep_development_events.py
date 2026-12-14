#!/usr/bin/env python3
"""Public CI: inspect exact Git package tree changes; never access private records."""
import argparse
import json
import subprocess
from pathlib import PurePosixPath

def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()

def inventory(ref):
    doc=json.loads(git("show",ref+":registry/inventory.json"))
    return {e["id"]:e for e in doc["entries"] if e.get("owner")=="founder" and e["kind"] in ("skill","plugin") and e.get("path")}

def tree(ref,path):
    return git("rev-parse",ref+":"+path)

def changes(before,after):
    old=inventory(before)
    new=inventory(after)
    rows=[]
    for id,e in sorted(new.items()):
        path=e["path"]
        p=PurePosixPath(path)
        if p.is_absolute() or ".." in p.parts or not path.startswith(("skills/","plugins/")):
            raise ValueError("invalid package path")
        key=tree(after,path)
        prior=old.get(id)
        if prior and prior["path"]==path and tree(before,path)==key:
            continue
        rows.append(dict(source_namespace="skill-house" if e["kind"]=="skill" else "skill-house-candidate",
                         scope="founder",source_id=id,edition="house" if e["kind"]=="skill" else "repository",
                         release_key="git-tree:"+key,profile="standalone_skill" if e["kind"]=="skill" else None,
                         version_label=e.get("version"),source_ref="git:"+after))
    return rows,sorted(set(old)-set(new))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--before",required=True)
    p.add_argument("--after",required=True)
    p.add_argument("--output",required=True)
    args=p.parse_args()
    before=git("rev-parse",args.before)
    after=git("rev-parse",args.after)
    rows,removed=changes(before,after)
    # Contains only already-public repository identities; never a private registry lookup.
    with open(args.output,"w") as f:
        json.dump(dict(schema=1,before=before,after=after,events=rows,removed=removed),f,indent=2)
    print(f"QEP candidate events: {len(rows)}; removed: {len(removed)}; private intake requires authenticated bridge")
if __name__=="__main__":
    main()
