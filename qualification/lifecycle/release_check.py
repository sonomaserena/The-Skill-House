"""Read-only release gate for an authorized local private SQLite registry."""
import argparse
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from .service import read_status, require_release

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("db","namespace","scope","source-id","edition","release-key","preflight-static-verdict"):
        p.add_argument("--"+key,required=True)
    a=p.parse_args()
    try:
        with sqlite3.connect(Path(a.db).resolve().as_uri()+"?mode=ro",uri=True) as db:
            status=read_status(db,namespace=a.namespace,scope=a.scope,source_id=a.source_id,edition=a.edition,
                               release_key=a.release_key,now=datetime.now(timezone.utc).isoformat())
            require_release(status,preflight_static_verdict=a.preflight_static_verdict)
        print(json.dumps({"release_allowed":True,"qualification":status["qualification"]}))
        return 0
    except Exception:
        print(json.dumps({"release_allowed":False,"reason":"Qualification or structural gate blocked or unavailable"}))
        return 1

if __name__=="__main__":
    raise SystemExit(main())
