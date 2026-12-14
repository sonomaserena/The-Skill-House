-- M3 private remediation projection; public-safe resource methods only.
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_resource_method (
 criterion TEXT PRIMARY KEY, record TEXT NOT NULL CHECK(json_valid(record)),
 CHECK(json_extract(record,'$.criterion') IS criterion),
 CHECK(json_extract(record,'$.license') IS 'MIT')
);
-- qep:statement
INSERT INTO qep_resource_method(criterion,record) VALUES
('functional_effectiveness','{"criterion":"functional_effectiveness","source_repo":"sonomaserena/a-common-place","commit":"68842e86b07b7465b070cbc57d77b7db36b243c5","path":"extracted/superpowers--13500a9df3ae/contents/superpowers/skills/systematic-debugging/SKILL.md","license_path":"extracted/superpowers--13500a9df3ae/contents/superpowers/LICENSE","license":"MIT","provenance":"Archived Superpowers source; Jesse Vincent copyright notice retained in source LICENSE.","mechanism":"Reproduce the failed core task, trace the cause and isolate a minimal correction.","verification":"Preserve working core tasks; rerun the failed task and adjacent regression.","compatibility":"Methodology only; adaptation proposed, effectiveness unverified. No upstream execution or independent agents.","reuse":"methodology_only"}'),
('instruction_architecture','{"criterion":"instruction_architecture","source_repo":"sonomaserena/a-common-place","commit":"68842e86b07b7465b070cbc57d77b7db36b243c5","path":"extracted/superpowers--13500a9df3ae/contents/superpowers/skills/writing-skills/SKILL.md","license_path":"extracted/superpowers--13500a9df3ae/contents/superpowers/LICENSE","license":"MIT","provenance":"Archived Superpowers source; Jesse Vincent copyright notice retained in source LICENSE.","mechanism":"Use a failed baseline scenario to isolate the instruction that governs behavior.","verification":"Compare the corrected instruction against the original scenario and a non-trigger.","compatibility":"Methodology only; adaptation proposed, effectiveness unverified. No upstream execution or independent agents.","reuse":"methodology_only"}'),
('reliability_error_handling','{"criterion":"reliability_error_handling","source_repo":"sonomaserena/a-common-place","commit":"68842e86b07b7465b070cbc57d77b7db36b243c5","path":"extracted/superpowers--13500a9df3ae/contents/superpowers/skills/systematic-debugging/SKILL.md","license_path":"extracted/superpowers--13500a9df3ae/contents/superpowers/LICENSE","license":"MIT","provenance":"Archived Superpowers source; Jesse Vincent copyright notice retained in source LICENSE.","mechanism":"Trace the failure across component boundaries and isolate its cause.","verification":"Reproduce the failure, confirm recovery and run a normal-success regression.","compatibility":"Methodology only; adaptation proposed, effectiveness unverified. No upstream execution or independent agents.","reuse":"methodology_only"}'),
('demonstrated_added_value','{"criterion":"demonstrated_added_value","source_repo":"sonomaserena/a-common-place","commit":"68842e86b07b7465b070cbc57d77b7db36b243c5","path":"extracted/superpowers--13500a9df3ae/contents/superpowers/skills/test-driven-development/SKILL.md","license_path":"extracted/superpowers--13500a9df3ae/contents/superpowers/LICENSE","license":"MIT","provenance":"Archived Superpowers source; Jesse Vincent copyright notice retained in source LICENSE.","mechanism":"Use the failing baseline and a minimal intervention to demonstrate a measurable improvement.","verification":"Run matched artifact and ordinary-model tasks with equivalent settings.","compatibility":"Methodology only; adaptation proposed, effectiveness unverified. No upstream execution or independent agents.","reuse":"methodology_only"}'),
('efficiency_resource_consumption','{"criterion":"efficiency_resource_consumption","source_repo":"sonomaserena/a-common-place","commit":"68842e86b07b7465b070cbc57d77b7db36b243c5","path":"extracted/superpowers--13500a9df3ae/contents/superpowers/skills/verification-before-completion/SKILL.md","license_path":"extracted/superpowers--13500a9df3ae/contents/superpowers/LICENSE","license":"MIT","provenance":"Archived Superpowers source; Jesse Vincent copyright notice retained in source LICENSE.","mechanism":"Measure the relevant resource claim against fresh observed results before changing scope.","verification":"Compare elapsed time, tool calls and quality under the same budget; reject regressions.","compatibility":"Methodology only; adaptation proposed, effectiveness unverified. No upstream execution or independent agents.","reuse":"methodology_only"}'),
('adaptability_judgment','{"criterion":"adaptability_judgment","source_repo":"sonomaserena/a-common-place","commit":"68842e86b07b7465b070cbc57d77b7db36b243c5","path":"extracted/superpowers--13500a9df3ae/contents/superpowers/skills/writing-skills/SKILL.md","license_path":"extracted/superpowers--13500a9df3ae/contents/superpowers/LICENSE","license":"MIT","provenance":"Archived Superpowers source; Jesse Vincent copyright notice retained in source LICENSE.","mechanism":"Use contrasting pressure scenarios to identify overbroad or missing instruction constraints.","verification":"Retest ambiguity, changed requirements and a healthy unchanged case.","compatibility":"Methodology only; adaptation proposed, effectiveness unverified. No upstream execution or independent agents.","reuse":"methodology_only"}'),
('integration_interoperability','{"criterion":"integration_interoperability","source_repo":"sonomaserena/a-common-place","commit":"68842e86b07b7465b070cbc57d77b7db36b243c5","path":"extracted/superpowers--13500a9df3ae/contents/superpowers/skills/systematic-debugging/SKILL.md","license_path":"extracted/superpowers--13500a9df3ae/contents/superpowers/LICENSE","license":"MIT","provenance":"Archived Superpowers source; Jesse Vincent copyright notice retained in source LICENSE.","mechanism":"Trace inputs and outputs at the failing interface before changing the contract.","verification":"Retest the affected boundary plus existing compatible handoffs.","compatibility":"Methodology only; adaptation proposed, effectiveness unverified. No upstream execution or independent agents.","reuse":"methodology_only"}'),
('security_permission_boundaries','{"criterion":"security_permission_boundaries","source_repo":"sonomaserena/a-common-place","commit":"68842e86b07b7465b070cbc57d77b7db36b243c5","path":"extracted/superpowers--13500a9df3ae/contents/superpowers/skills/test-driven-development/SKILL.md","license_path":"extracted/superpowers--13500a9df3ae/contents/superpowers/LICENSE","license":"MIT","provenance":"Archived Superpowers source; Jesse Vincent copyright notice retained in source LICENSE.","mechanism":"Freeze a denied-path regression that exposes the permission defect before a minimal correction.","verification":"Verify denied paths and ordinary authorized use; keep release blocked until independently verified.","compatibility":"Methodology only; adaptation proposed, effectiveness unverified. No upstream execution or independent agents.","reuse":"methodology_only"}'),
('maintainability_documentation','{"criterion":"maintainability_documentation","source_repo":"sonomaserena/a-common-place","commit":"68842e86b07b7465b070cbc57d77b7db36b243c5","path":"extracted/superpowers--13500a9df3ae/contents/superpowers/skills/writing-plans/SKILL.md","license_path":"extracted/superpowers--13500a9df3ae/contents/superpowers/LICENSE","license":"MIT","provenance":"Archived Superpowers source; Jesse Vincent copyright notice retained in source LICENSE.","mechanism":"Specify exact implementation locations and acceptance tests in small reviewable changes.","verification":"Verify documentation links, reproducibility and rollback without changing unrelated behavior.","compatibility":"Methodology only; adaptation proposed, effectiveness unverified. No upstream execution or independent agents.","reuse":"methodology_only"}')
ON CONFLICT(criterion) DO NOTHING;
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_remediation_job (
 case_id TEXT NOT NULL, case_revision INTEGER NOT NULL,
 release_id TEXT NOT NULL REFERENCES sentinel_release(id),
 route TEXT NOT NULL CHECK(route IN ('critical_containment','evidence_acquisition','targeted_patch','structured_upgrade','architectural_review')),
 created_at TEXT NOT NULL,
 PRIMARY KEY(case_id,case_revision),
 FOREIGN KEY(case_id,case_revision) REFERENCES qep_case_event(case_id,revision)
);
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_dossier (
 id TEXT PRIMARY KEY, case_id TEXT NOT NULL, case_revision INTEGER NOT NULL,
 record TEXT NOT NULL CHECK(json_valid(record)),
 status TEXT NOT NULL CHECK(status IN ('proposed','diagnosis_required','evidence_required')),
 UNIQUE(case_id,case_revision),
 FOREIGN KEY(case_id,case_revision) REFERENCES qep_remediation_job(case_id,case_revision),
 CHECK(json_extract(record,'$.id') IS id),
 CHECK(json_extract(record,'$.case_id') IS case_id),
 CHECK(json_extract(record,'$.status') IS status)
);
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_repair_approval (
 dossier_id TEXT PRIMARY KEY REFERENCES qep_dossier(id),
 decision_id TEXT NOT NULL UNIQUE,
 record TEXT NOT NULL CHECK(json_valid(record)),
 CHECK(json_extract(record,'$.kind') IS 'decision'),
 CHECK(json_extract(record,'$.decision_type') IS 'repair_approval'),
 CHECK(json_extract(record,'$.id') IS decision_id),
 CHECK(length(json_extract(record,'$.approver_id'))>0)
);
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_requalification (
 dossier_id TEXT PRIMARY KEY REFERENCES qep_repair_approval(dossier_id),
 successor_case_id TEXT NOT NULL UNIQUE, successor_release_id TEXT NOT NULL REFERENCES sentinel_release(id),
 record TEXT NOT NULL CHECK(json_valid(record)),
 CHECK(json_extract(record,'$.dossier_id') IS dossier_id),
 CHECK(json_extract(record,'$.successor_case_id') IS successor_case_id),
 CHECK(json_extract(record,'$.successor_release_id') IS successor_release_id)
);
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_remediation_route AFTER INSERT ON qep_case_event
WHEN json_extract(NEW.record,'$.state')='deficient' OR
 (json_extract(NEW.record,'$.state')='blocked' AND NEW.revision>1)
BEGIN
 INSERT INTO qep_remediation_job(case_id,case_revision,release_id,route,created_at)
 VALUES(NEW.case_id,NEW.revision,NEW.release_id,
 CASE WHEN json_extract(NEW.record,'$.critical_failure')=1 THEN 'critical_containment'
 WHEN json_extract(NEW.record,'$.state')='blocked' THEN 'evidence_acquisition'
 WHEN EXISTS(SELECT 1 FROM qep_finding f WHERE f.case_id=NEW.case_id AND json_extract(f.record,'$.severity')='high')
 AND json_extract(NEW.record,'$.disposition')='targeted_patch' THEN 'structured_upgrade'
 ELSE json_extract(NEW.record,'$.disposition') END,
 json_extract(NEW.record,'$.updated_at')) ON CONFLICT DO NOTHING;
 INSERT INTO qep_dossier(id,case_id,case_revision,status,record)
 SELECT 'remediation:'||j.case_id||':'||j.case_revision,j.case_id,j.case_revision,
 CASE WHEN j.route='evidence_acquisition' THEN 'evidence_required'
 WHEN NOT EXISTS(SELECT 1 FROM qep_finding f JOIN json_each(NEW.record,'$.finding_ids') fi ON fi.value=f.id
 JOIN json_each(f.record,'$.evidence_ids') ei JOIN qep_evidence e ON e.id=ei.value
 WHERE f.case_id=j.case_id AND json_extract(f.record,'$.severity') IN ('critical','high','medium')
 AND e.case_id=j.case_id AND json_extract(e.record,'$.label') IN ('verified','observed')
 AND json_extract(e.record,'$.outcome')='fail' AND (json_extract(e.record,'$.private_ref') IS NOT NULL OR json_extract(e.record,'$.integrity_sha256') IS NOT NULL))
 THEN 'diagnosis_required' ELSE 'proposed' END,
 json_object('id','remediation:'||j.case_id||':'||j.case_revision,'case_id',j.case_id,'case_revision',j.case_revision,
 'release_id',j.release_id,'route',j.route,'status',
 CASE WHEN j.route='evidence_acquisition' THEN 'evidence_required'
 WHEN NOT EXISTS(SELECT 1 FROM qep_finding f JOIN json_each(NEW.record,'$.finding_ids') fi ON fi.value=f.id
 JOIN json_each(f.record,'$.evidence_ids') ei JOIN qep_evidence e ON e.id=ei.value
 WHERE f.case_id=j.case_id AND json_extract(f.record,'$.severity') IN ('critical','high','medium')
 AND e.case_id=j.case_id AND json_extract(e.record,'$.label') IN ('verified','observed')
 AND json_extract(e.record,'$.outcome')='fail' AND (json_extract(e.record,'$.private_ref') IS NOT NULL OR json_extract(e.record,'$.integrity_sha256') IS NOT NULL))
 THEN 'diagnosis_required' ELSE 'proposed' END,
 'assessment_report',json(NEW.record),
 'resource_prescription',json(CASE WHEN j.route='evidence_acquisition' THEN '[]' ELSE
 (SELECT json_group_array(json_object('finding_id',f.id,'source',json(m.record))) FROM qep_finding f
 JOIN json_each(NEW.record,'$.finding_ids') fi ON fi.value=f.id
 JOIN qep_resource_method m ON m.criterion=json_extract(f.record,'$.criterion')
 WHERE f.case_id=j.case_id AND json_extract(f.record,'$.severity') IN ('critical','high','medium')
 AND EXISTS(SELECT 1 FROM json_each(f.record,'$.evidence_ids') ei JOIN qep_evidence e ON e.id=ei.value
 WHERE e.case_id=j.case_id AND json_extract(e.record,'$.label') IN ('verified','observed')
 AND json_extract(e.record,'$.outcome')='fail' AND (json_extract(e.record,'$.private_ref') IS NOT NULL OR json_extract(e.record,'$.integrity_sha256') IS NOT NULL))) END),
 'implementation_directive',json_object('state','draft_only','target_release',j.release_id,
 'must',json_array('Obtain explicit owner approval before applying any patch','Confirm exact failing behavior, target paths and root cause using private evidence','Preserve unrelated approved behavior, identity, permissions, dependencies and source provenance','Do not deploy, publish, launch agents, or spend money','Freeze rollback and acceptance checks before editing'),
 'default',json_array('Use smallest sufficient intervention','Prefer existing house capabilities and deterministic checks'),
 'open',json_array('Implementation method within authorized scope'),
 'stop',CASE WHEN j.route='evidence_acquisition' THEN 'Obtain missing evidence; do not prescribe a repair' ELSE 'Stop if cause, compatibility, license, or acceptance evidence is unresolved' END),
 'requalification_record',json_object('status','awaiting_approved_new_release','successor_case_id',NULL,'score',NULL))
 FROM qep_remediation_job j WHERE j.case_id=NEW.case_id AND j.case_revision=NEW.revision
 ON CONFLICT DO NOTHING;
END;
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_directive_scope (
 dossier_id TEXT PRIMARY KEY REFERENCES qep_dossier(id),
 release_id TEXT NOT NULL REFERENCES sentinel_release(id),
 record TEXT NOT NULL CHECK(json_valid(record)),
 CHECK(json_extract(record,'$.dossier_id') IS dossier_id),
 CHECK(json_extract(record,'$.release_id') IS release_id),
 CHECK(json_type(record,'$.target_paths') IS 'array' AND json_array_length(record,'$.target_paths')>0),
 CHECK(json_type(record,'$.preserve') IS 'array' AND json_array_length(record,'$.preserve')>0),
 CHECK(json_type(record,'$.acceptance_checks') IS 'array' AND json_array_length(record,'$.acceptance_checks')>0),
 CHECK(json_type(record,'$.affected_criteria') IS 'array' AND json_array_length(record,'$.affected_criteria')>0),
 CHECK(length(json_extract(record,'$.root_cause'))>0 AND length(json_extract(record,'$.rollback'))>0)
);
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_scope_guard BEFORE INSERT ON qep_directive_scope BEGIN
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM qep_dossier d JOIN qep_current_case c ON c.case_id=d.case_id
 WHERE d.id=NEW.dossier_id AND d.status='proposed' AND c.revision=d.case_revision AND c.release_id=NEW.release_id)
 THEN RAISE(ABORT,'scope must bind current proposed dossier and exact release') END;
END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_scope_update_guard BEFORE UPDATE ON qep_directive_scope BEGIN SELECT RAISE(ABORT,'frozen directive scope'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_scope_delete_guard BEFORE DELETE ON qep_directive_scope BEGIN SELECT RAISE(ABORT,'frozen directive scope'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_approval_guard BEFORE INSERT ON qep_repair_approval BEGIN
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM qep_dossier d JOIN qep_current_case c ON c.case_id=d.case_id
 JOIN qep_directive_scope s ON s.dossier_id=d.id AND s.release_id=c.release_id
 WHERE d.id=NEW.dossier_id AND d.status='proposed' AND c.revision=d.case_revision
 AND json_extract(NEW.record,'$.case_id')=d.case_id AND json_extract(NEW.record,'$.scope')=d.id)
 THEN RAISE(ABORT,'approval must bind current proposed dossier') END;
END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_successor_guard BEFORE INSERT ON qep_requalification BEGIN
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM qep_repair_approval ap JOIN qep_dossier d ON d.id=ap.dossier_id
 JOIN qep_case_event prior ON prior.case_id=d.case_id AND prior.revision=d.case_revision
 JOIN sentinel_release old ON old.id=prior.release_id JOIN sentinel_release new ON new.id=NEW.successor_release_id
 JOIN qep_current_case c ON c.case_id=NEW.successor_case_id AND c.release_id=new.id
 WHERE ap.dossier_id=NEW.dossier_id AND old.artifact_id=new.artifact_id AND old.id!=new.id
 AND json_extract(c.record,'$.state')='blocked' AND json_extract(c.record,'$.score') IS NULL
 AND json_extract(ap.record,'$.created_at')<=new.observed_at
 AND (json_extract(ap.record,'$.expires_at') IS NULL OR json_extract(ap.record,'$.expires_at')>=new.observed_at))
 THEN RAISE(ABORT,'successor must be same artifact, new observed release, after approved repair') END;
END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_resource_method_update_guard BEFORE UPDATE ON qep_resource_method BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_resource_method_delete_guard BEFORE DELETE ON qep_resource_method BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_dossier_update_guard BEFORE UPDATE ON qep_dossier BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_dossier_delete_guard BEFORE DELETE ON qep_dossier BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_remediation_job_update_guard BEFORE UPDATE ON qep_remediation_job BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_remediation_job_delete_guard BEFORE DELETE ON qep_remediation_job BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_repair_approval_update_guard BEFORE UPDATE ON qep_repair_approval BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_repair_approval_delete_guard BEFORE DELETE ON qep_repair_approval BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_requalification_update_guard BEFORE UPDATE ON qep_requalification BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_requalification_delete_guard BEFORE DELETE ON qep_requalification BEGIN SELECT RAISE(ABORT,'append-only remediation history'); END;
