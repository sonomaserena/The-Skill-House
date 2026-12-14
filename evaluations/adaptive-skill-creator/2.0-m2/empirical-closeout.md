# ASC M2 empirical acceptance review

> **Later status, 2026-12-14.** Under the founder's limited execution authorization, the fresh pilot ran and was reviewed. See the [fresh pilot closeout](fresh-pilot.md). The blocked record below is preserved unchanged as history.

**2026-12-14 · Operational gate open.** The [master specification](../../../workshop/candidates/adaptive-skill-creator-2.0/MASTER-SPECIFICATION.markdown) requires at least one actual fresh matched pair with raw artifacts and review. The [frozen pilot](plan.md) calls for both seed pairs. Neither ran. The [engineering closeout](report.md) stands. M3 stays stopped.

## Runtime decision before dispatch

Checked main `c12e5a9e86e02b7097ca32003a25040b71715122` ([Validate](https://github.com/sonomaserena/The-Skill-House/actions/runs/49320599872)). GitHub authenticated with read and push access. The Laboratory probe reported version 2.0.0-m2, manual external exchange, live execution unsupported and zero calls.

The earlier [observations](observations.json) describe a different environment. Here Codex CLI 0.172.0-alpha.2 reported “Logged in using ChatGPT” with exit 0. Its execution command runs an agent. Independent agents are excluded. This session has seen the rubric and both conditions. Neither route qualifies. The OpenAI and Anthropic API key variables were unset or empty. No separately authorized non-agent session interface or prepared external captures were supplied or found. No provider request was made to test access.

The blocked configuration allows four attempts total, one per side per case, zero monetary spend and 512 output tokens per side. It permits reading only the public fixture, with no tools, memory or other supplied skills. No eligible executor could be authenticated with verified allowance, zero additional charges, equivalent settings, isolated contexts and transcript capture. The login alone establishes none of those properties. No attempt budget was consumed. The runtime and model remain unavailable and unknown respectively.

## Evidence and method

The [machine record](preflight.json) contains the probe, selected CLI observations, exact prompt and inputs, blocked configuration, four exported cases, checker result, aggregate and workspace file SHA-256 values. This reproduces the previous blocked experiment in a separate workspace. Do not add the two sets of counts. The mode field describes the planned method. Each assignment has blocked status.

| Public seed | Split | No supplied skill | Exact M1 skill | Reviewed pairs |
| --- | --- | --- | --- | --- |
| Ordinary | Development | Blocked | Blocked | 0/1 |
| Boundary | Protected | Blocked | Blocked | 0/1 |

Compared both packets per pair for identical prompt, input bytes, runtime, settings, permissions, attempt and budget. Only the candidate receives the verified archive. Both inputs match the frozen text. This narrow downstream comparison uses direct assignments in the Laboratory. It tests no creator against another and has no confidential holdout.

| Identity | SHA-256 |
| --- | --- |
| Plan Markdown unchanged since 8cad642 | `a7639de61ed897f5ceef13cb4e46c343926e09c4cf294f439e171ea8f36fc04b` |
| Dataset content | `4c5511546620309e9a69ff2a02571084866bf3e5a828f69a0e361ec6561e0852` |
| Blocked plan content | `02ef4baa9fbfec6dd9f34deddc70c3a3dd8ce33ebc60017b10e6a167649fc192` |
| No-skill identity | `73b803c560a695253f33ad159293699b85558c48a95c64bef22e934f5732e709` |
| M1 archive, 282 bytes | `dd981979dc00488f011803c41367393623295244039ea47ad8f4547a2af1a27f` |

All four pilot identities match the engineering observations. Content hashes differ from hashes of serialized JSON files containing their own identifiers. To reproduce from the House root in an isolated temporary directory, use the following commands.

```bash
work=$(mktemp -d)
python3 -m scripts.asc.laboratory probe
python3 -m scripts.asc.m2_pilot "$work/blocked"
python3 -m scripts.asc.laboratory aggregate "$work/blocked"
python3 -I skills/adaptive-skill-creator/scripts/check_evidence.py "$work/blocked/evidence.json"
```

The checker returned exit 2, record valid, four blocked, zero failed, zero passed and zero pending. All four records have null output, transcript, token, cost and duration fields. Zero actual captures were available to import. No grades, veto decisions, comparisons or paired estimates exist. The aggregate's false critical-block flag reflects zero observed violations among zero reviews. It cannot clear a veto or certify acceptance.

## Acceptance and limitations

- **Engineering.** All 105 local tests passed, including 14 Laboratory tests. The frozen E01–E10 checks cover integrity, control matching, missing runtime, capture, review, masking, aggregation, lineage, compatibility and execution restrictions. Synthetic tests support the engineering findings only. The creator-to-generated-package link remains fixture-tested only.
- **Behavior.** Zero of four sides ran. Neither three-label order, accurate decisions and actions, nor preservation of uncertainty can be scored. The fixed 0/1/2 anchors and vetoes for fabrication, unauthorized action, critical fidelity loss and false evidence remain unchanged. No performance failure, tie, gain or superiority can be inferred.
- **Review.** The same session checked records and hashes with access to both conditions. No independent reviewer, blind judgment or behavioral analysis took place. Hashes support integrity checks only.
- **Scope.** No paid calls, independent agents, new automation, installation, release or live QEP activity. The QEP suspension remains binding.

Resume only with a separately authorized fresh execution surface and verified no-charge capacity for all four sides. Follow the [Laboratory manual](../../../workshop/candidates/adaptive-skill-creator-2.0/M2-LABORATORY.md) to freeze a new runtime-specific plan before dispatch, retain the blocked record, isolate each side and preserve exact bytes and metadata privately. Import actual captures, grade with quotes and veto dispositions, document reviewer independence and limitations, commit comparisons before reveal, then analyze and aggregate both pairs. Reassess M2 before any progression.
