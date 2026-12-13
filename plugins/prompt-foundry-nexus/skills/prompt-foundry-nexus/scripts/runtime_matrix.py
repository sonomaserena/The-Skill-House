#!/usr/bin/env python3
"""Descriptive cross-runtime scorecard; never relaxes paired comparison gates."""
import argparse
import json
import sys
from pathlib import Path
from evaluate import grade, require

def matrix(suite, runs):
    require(len(runs)>=2,"at least two run files required")
    reports=[grade(suite,p) for p in runs]
    require(len({r['run_id'] for r in reports})==len(reports),"duplicate run IDs")
    require(len({r['candidate_revision'] for r in reports})==1,"use same prompt-system revision for cross-runtime scorecard")
    return {"suite_sha256":reports[0]['suite_sha256'],"candidate_revision":reports[0]['candidate_revision'],"rows":[{k:r[k] for k in ('run_id','method','conditions','counts','total','critical_failures','all_suite_cases_pass')} for r in reports],"limitations":"Descriptive separate strata only. No pooled score, winner or superiority. Methods and conditions may differ; blocked and pending cases are retained. Use evaluate.py compare for matched within-runtime version comparisons."}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--suite',required=True,type=Path);p.add_argument('--run',required=True,type=Path,action='append');a=p.parse_args()
    try: print(json.dumps(matrix(a.suite,a.run),indent=2));return 0
    except Exception as exc: print(json.dumps({'error':str(exc)}),file=sys.stderr);return 1
if __name__=='__main__':sys.exit(main())
