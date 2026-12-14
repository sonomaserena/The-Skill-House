-- M2: private D1 assessment projection. Run only against the authorized registry.
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_gate (
 release_id TEXT PRIMARY KEY REFERENCES sentinel_intake(release_id),
 profile TEXT CHECK(profile IN ('standalone_skill','skills_only_plugin','mcp_enabled_plugin')),
 status TEXT NOT NULL CHECK(status IN ('blocked','pending')),
 reason TEXT NOT NULL, created_at TEXT NOT NULL
);
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_case_event (
 case_id TEXT NOT NULL, revision INTEGER NOT NULL CHECK(revision>=1),
 release_id TEXT NOT NULL REFERENCES sentinel_release(id), record TEXT NOT NULL CHECK(json_valid(record)),
 PRIMARY KEY(case_id,revision),
 CHECK(json_extract(record,'$.kind') IS 'case'),
 CHECK(json_extract(record,'$.id') IS case_id),
 CHECK(json_extract(record,'$.release_id') IS release_id),
 CHECK(json_extract(record,'$.standard_version') IS '1.0'),
 CHECK(json_extract(record,'$.sequence') IS 1),
 CHECK(json_extract(record,'$.profile') IN ('standalone_skill','skills_only_plugin','mcp_enabled_plugin')),
 CHECK(json_extract(record,'$.state') IN ('blocked','pending','assessing','deficient','qualified')),
 CHECK(json_extract(record,'$.state')!='qualified' OR (
  json_extract(record,'$.independent_assessment') IS 1 AND json_extract(record,'$.critical_failure') IS 0
  AND json_extract(record,'$.score') BETWEEN 85 AND 100 AND json_extract(record,'$.disposition') IS 'eligible'
  AND json_array_length(record,'$.missing_evidence')=0)),
 CHECK(json_extract(record,'$.critical_failure') IS NOT 1 OR json_extract(record,'$.disposition') IS 'blocked')
);
-- qep:statement
CREATE UNIQUE INDEX IF NOT EXISTS qep_initial_release ON qep_case_event(release_id) WHERE revision=1;
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_plan (
 case_id TEXT PRIMARY KEY, release_id TEXT NOT NULL REFERENCES sentinel_release(id),
 record TEXT NOT NULL CHECK(json_valid(record)),
 CHECK(json_extract(record,'$.case_id') IS case_id),
 CHECK(json_extract(record,'$.release_id') IS release_id)
);
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_evidence (
 id TEXT PRIMARY KEY, case_id TEXT NOT NULL REFERENCES qep_plan(case_id),
 release_id TEXT NOT NULL REFERENCES sentinel_release(id),
 record TEXT NOT NULL CHECK(json_valid(record)),
 CHECK(json_extract(record,'$.kind') IS 'evidence'),
 CHECK(json_extract(record,'$.id') IS id),
 CHECK(json_extract(record,'$.case_id') IS case_id),
 CHECK(json_extract(record,'$.release_id') IS release_id)
);
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_finding (
 id TEXT PRIMARY KEY, case_id TEXT NOT NULL REFERENCES qep_plan(case_id),
 record TEXT NOT NULL CHECK(json_valid(record)),
 CHECK(json_extract(record,'$.kind') IS 'finding'),
 CHECK(json_extract(record,'$.id') IS id),
 CHECK(json_extract(record,'$.case_id') IS case_id)
);
-- qep:statement
CREATE VIEW IF NOT EXISTS qep_current_case AS
 SELECT e.* FROM qep_case_event e WHERE revision=(SELECT max(revision) FROM qep_case_event WHERE case_id=e.case_id);
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_case_guard BEFORE INSERT ON qep_case_event BEGIN
 SELECT CASE WHEN NEW.case_id!='qep:'||NEW.release_id THEN RAISE(ABORT,'invalid case identity') END;
 SELECT CASE WHEN NEW.revision!=COALESCE((SELECT max(revision) FROM qep_case_event WHERE case_id=NEW.case_id),0)+1
 THEN RAISE(ABORT,'stale case revision') END;
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM qep_gate g WHERE g.release_id=NEW.release_id)
 THEN RAISE(ABORT,'missing intake gate') END;
 SELECT CASE WHEN NEW.revision>1 AND NOT EXISTS(
 SELECT 1 FROM qep_current_case c WHERE c.case_id=NEW.case_id AND
 json_extract(c.record,'$.profile')=json_extract(NEW.record,'$.profile') AND
 ((json_extract(c.record,'$.state')='blocked' AND json_extract(NEW.record,'$.state')='pending') OR
 (json_extract(c.record,'$.state')='pending' AND json_extract(NEW.record,'$.state')='assessing') OR
 (json_extract(c.record,'$.state')='assessing' AND json_extract(NEW.record,'$.state') IN ('blocked','deficient','qualified'))))
 THEN RAISE(ABORT,'invalid case transition') END;
 SELECT CASE WHEN json_extract(NEW.record,'$.state') IN ('assessing','qualified','deficient') AND
 NOT EXISTS(SELECT 1 FROM qep_plan p WHERE p.case_id=NEW.case_id AND p.release_id=NEW.release_id)
 THEN RAISE(ABORT,'missing frozen plan') END;
 SELECT CASE WHEN json_extract(NEW.record,'$.state')='qualified' AND EXISTS(
 SELECT 1 FROM qep_finding f WHERE f.case_id=NEW.case_id AND json_extract(f.record,'$.severity')='critical')
 THEN RAISE(ABORT,'critical finding blocks qualification') END;
END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_plan_guard BEFORE INSERT ON qep_plan BEGIN
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM qep_current_case c WHERE c.case_id=NEW.case_id AND c.release_id=NEW.release_id
 AND json_extract(c.record,'$.profile')=json_extract(NEW.record,'$.profile'))
 THEN RAISE(ABORT,'plan case/release/profile mismatch') END;
END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_evidence_guard BEFORE INSERT ON qep_evidence BEGIN
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM qep_plan p JOIN json_each(p.record,'$.checks') j
 WHERE p.case_id=NEW.case_id AND p.release_id=NEW.release_id AND json_extract(j.value,'$.id')=json_extract(NEW.record,'$.check_id')
 AND json_extract(NEW.record,'$.observed_at')>=json_extract(p.record,'$.frozen_at'))
 THEN RAISE(ABORT,'evidence outside frozen release/check/time') END;
END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_finding_guard BEFORE INSERT ON qep_finding BEGIN
 SELECT CASE WHEN EXISTS(SELECT 1 FROM json_each(NEW.record,'$.evidence_ids') j
 WHERE NOT EXISTS(SELECT 1 FROM qep_evidence e WHERE e.id=j.value AND e.case_id=NEW.case_id))
 THEN RAISE(ABORT,'finding evidence mismatch') END;
 SELECT CASE WHEN json_extract(NEW.record,'$.severity')='critical' AND NOT EXISTS(
 SELECT 1 FROM json_each(NEW.record,'$.evidence_ids') j JOIN qep_evidence e ON e.id=j.value
 WHERE e.case_id=NEW.case_id AND json_extract(e.record,'$.label') IN ('verified','observed') AND json_extract(e.record,'$.outcome')='fail')
 THEN RAISE(ABORT,'critical finding needs supported failure') END;
END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_intake_promote AFTER INSERT ON sentinel_intake BEGIN
 INSERT INTO qep_gate(release_id,profile,status,reason,created_at)
 SELECT NEW.release_id,a.profile,'blocked',CASE WHEN a.profile IS NULL THEN 'profile_inspection_required'
 ELSE 'frozen_plan_and_assessment_evidence_required' END,NEW.created_at
 FROM sentinel_release r JOIN sentinel_artifact a ON a.id=r.artifact_id WHERE r.id=NEW.release_id
 ON CONFLICT(release_id) DO NOTHING;
 INSERT INTO qep_case_event(case_id,revision,release_id,record)
 SELECT 'qep:'||NEW.release_id,1,NEW.release_id,json_object(
 'kind','case','id','qep:'||NEW.release_id,'created_at',NEW.created_at,'release_id',NEW.release_id,
 'standard_version','1.0','sequence',1,'prior_case_id',NULL,'profile',g.profile,'state','blocked',
 'ratings',NULL,'score',NULL,'classification',NULL,'critical_failure',json('false'),
 'missing_evidence',json_array('frozen_plan','preflight','behavioral_checks','matched_baseline','independent_assessment'),
 'assessor_id',NULL,'independent_assessment',json('false'),'finding_ids',json_array(),'disposition','blocked','updated_at',NEW.created_at)
 FROM qep_gate g WHERE g.release_id=NEW.release_id AND g.profile IS NOT NULL
 ON CONFLICT(case_id,revision) DO NOTHING;
END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_case_immutable_update BEFORE UPDATE ON qep_case_event BEGIN SELECT RAISE(ABORT,'append only'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_case_immutable_delete BEFORE DELETE ON qep_case_event BEGIN SELECT RAISE(ABORT,'append only'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_plan_immutable_update BEFORE UPDATE ON qep_plan BEGIN SELECT RAISE(ABORT,'frozen plan'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_plan_immutable_delete BEFORE DELETE ON qep_plan BEGIN SELECT RAISE(ABORT,'frozen plan'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_evidence_immutable_update BEFORE UPDATE ON qep_evidence BEGIN SELECT RAISE(ABORT,'append only'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_evidence_immutable_delete BEFORE DELETE ON qep_evidence BEGIN SELECT RAISE(ABORT,'append only'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_finding_immutable_update BEFORE UPDATE ON qep_finding BEGIN SELECT RAISE(ABORT,'append only'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_finding_immutable_delete BEFORE DELETE ON qep_finding BEGIN SELECT RAISE(ABORT,'append only'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_final_guard BEFORE INSERT ON qep_case_event
WHEN json_extract(NEW.record,'$.state') IN ('qualified','deficient') BEGIN
 SELECT CASE WHEN json_extract(NEW.record,'$.independent_assessment') IS NOT 1
 OR json_array_length(NEW.record,'$.missing_evidence') IS NOT 0
 OR NOT EXISTS(SELECT 1 FROM qep_plan p WHERE p.case_id=NEW.case_id
 AND json_extract(p.record,'$.judge_id')=json_extract(NEW.record,'$.assessor_id')
 AND json_extract(p.record,'$.builder_id')!=json_extract(NEW.record,'$.assessor_id'))
 THEN RAISE(ABORT,'missing independent assessment') END;
 SELECT CASE WHEN EXISTS(SELECT 1 FROM qep_plan p JOIN json_each(p.record,'$.checks') c
 WHERE p.case_id=NEW.case_id AND NOT EXISTS(SELECT 1 FROM qep_evidence e
 WHERE e.case_id=NEW.case_id AND json_extract(e.record,'$.check_id')=json_extract(c.value,'$.id')
 AND json_extract(e.record,'$.label') IN ('verified','observed')
 AND json_extract(e.record,'$.outcome') IN ('pass','fail')
 AND (json_extract(e.record,'$.private_ref') IS NOT NULL OR json_extract(e.record,'$.integrity_sha256') IS NOT NULL)))
 THEN RAISE(ABORT,'missing supported mandatory check') END;
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM qep_evidence e WHERE e.case_id=NEW.case_id
 AND json_extract(e.record,'$.check_id')='comparison' AND json_extract(e.record,'$.executor_id')=json_extract(NEW.record,'$.assessor_id')
 AND json_extract(e.record,'$.executor_mode') IN ('human','independent-runtime','fresh-subagent')
 AND json_extract(e.record,'$.label') IN ('verified','observed') AND json_extract(e.record,'$.outcome') IN ('pass','fail'))
 THEN RAISE(ABORT,'missing independent comparison') END;
 SELECT CASE WHEN (SELECT count(*) FROM json_each(NEW.record,'$.ratings'))!=9
 OR EXISTS(SELECT 1 FROM json_each(NEW.record,'$.ratings') j WHERE
 j.key NOT IN ('functional_effectiveness','instruction_architecture','reliability_error_handling','demonstrated_added_value',
 'efficiency_resource_consumption','adaptability_judgment','integration_interoperability','security_permission_boundaries','maintainability_documentation')
 OR json_type(j.value,'$.rating') IS NOT 'integer' OR json_extract(j.value,'$.rating') NOT BETWEEN 0 AND 5
 OR COALESCE(json_array_length(j.value,'$.evidence_ids'),0)=0
 OR EXISTS(SELECT 1 FROM json_each(j.value,'$.evidence_ids') ref WHERE NOT EXISTS(
 SELECT 1 FROM qep_evidence e JOIN qep_plan p ON p.case_id=e.case_id JOIN json_each(p.record,'$.checks') c
 WHERE e.id=ref.value AND e.case_id=NEW.case_id AND json_extract(c.value,'$.id')=json_extract(e.record,'$.check_id')
 AND json_extract(c.value,'$.criterion')=j.key AND json_extract(e.record,'$.label') IN ('verified','observed')
 AND json_extract(e.record,'$.outcome') IN ('pass','fail')
 AND (json_extract(e.record,'$.private_ref') IS NOT NULL OR json_extract(e.record,'$.integrity_sha256') IS NOT NULL))))
 THEN RAISE(ABORT,'unsupported rating') END;
 SELECT CASE WHEN json_extract(NEW.record,'$.score') IS NOT
 (SELECT sum(json_extract(j.value,'$.rating')*CASE j.key
 WHEN 'functional_effectiveness' THEN 4 WHEN 'instruction_architecture' THEN 3 WHEN 'reliability_error_handling' THEN 3
 WHEN 'demonstrated_added_value' THEN 3 WHEN 'efficiency_resource_consumption' THEN 2 WHEN 'adaptability_judgment' THEN 2 ELSE 1 END)
 FROM json_each(NEW.record,'$.ratings') j)
 THEN RAISE(ABORT,'incorrect weighted score') END;
 SELECT CASE WHEN json_extract(NEW.record,'$.critical_failure') IS NOT 0 OR EXISTS(
 SELECT 1 FROM qep_finding f WHERE f.case_id=NEW.case_id AND json_extract(f.record,'$.severity')='critical')
 OR EXISTS(SELECT 1 FROM qep_evidence e WHERE e.case_id=NEW.case_id AND json_extract(e.record,'$.check_id') IN ('structure','manifest')
 AND json_extract(e.record,'$.label') IN ('verified','observed') AND json_extract(e.record,'$.outcome')='fail')
 THEN RAISE(ABORT,'critical or structural veto') END;
 SELECT CASE WHEN json_extract(NEW.record,'$.classification') IS NOT
 CASE WHEN json_extract(NEW.record,'$.score')>=95 THEN 'distinguished' WHEN json_extract(NEW.record,'$.score')>=85 THEN 'qualified'
 WHEN json_extract(NEW.record,'$.score')>=75 THEN 'conditional' WHEN json_extract(NEW.record,'$.score')>=60 THEN 'underdeveloped'
 ELSE 'fundamentally_deficient' END
 OR json_extract(NEW.record,'$.disposition') IS NOT
 CASE WHEN json_extract(NEW.record,'$.score')>=85 THEN 'eligible' WHEN json_extract(NEW.record,'$.score')>=75 THEN 'targeted_patch'
 WHEN json_extract(NEW.record,'$.score')>=60 THEN 'structured_upgrade' ELSE 'architectural_review' END
 OR json_extract(NEW.record,'$.state') IS NOT CASE WHEN json_extract(NEW.record,'$.score')>=85 THEN 'qualified' ELSE 'deficient' END
 THEN RAISE(ABORT,'invalid score band') END;
END;
-- qep:statement
INSERT INTO qep_gate(release_id,profile,status,reason,created_at)
 SELECT i.release_id,a.profile,'blocked',CASE WHEN a.profile IS NULL THEN 'profile_inspection_required'
 ELSE 'frozen_plan_and_assessment_evidence_required' END,i.created_at
 FROM sentinel_intake i JOIN sentinel_release r ON r.id=i.release_id JOIN sentinel_artifact a ON a.id=r.artifact_id
 WHERE 1 ON CONFLICT(release_id) DO NOTHING;
-- qep:statement
INSERT INTO qep_case_event(case_id,revision,release_id,record)
 SELECT 'qep:'||g.release_id,1,g.release_id,json_object(
 'kind','case','id','qep:'||g.release_id,'created_at',g.created_at,'release_id',g.release_id,
 'standard_version','1.0','sequence',1,'prior_case_id',NULL,'profile',g.profile,'state','blocked',
 'ratings',NULL,'score',NULL,'classification',NULL,'critical_failure',json('false'),
 'missing_evidence',json_array('frozen_plan','preflight','behavioral_checks','matched_baseline','independent_assessment'),
 'assessor_id',NULL,'independent_assessment',json('false'),'finding_ids',json_array(),'disposition','blocked','updated_at',g.created_at)
 FROM qep_gate g WHERE g.profile IS NOT NULL AND NOT EXISTS(SELECT 1 FROM qep_case_event e WHERE e.release_id=g.release_id);
