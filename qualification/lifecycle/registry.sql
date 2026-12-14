-- qep:statement
CREATE TABLE IF NOT EXISTS qep_development_event (
 event_id TEXT PRIMARY KEY, source_namespace TEXT NOT NULL, scope TEXT NOT NULL,
 source_id TEXT NOT NULL, edition TEXT NOT NULL, release_key TEXT NOT NULL,
 profile TEXT CHECK(profile IN ('standalone_skill','skills_only_plugin','mcp_enabled_plugin')),
 version_label TEXT, observed_at TEXT NOT NULL, source_ref TEXT NOT NULL,
 UNIQUE(source_namespace,scope,source_id,edition,release_key)
);
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_event_ingest AFTER INSERT ON qep_development_event BEGIN
 INSERT INTO sentinel_artifact(source_namespace,scope,source_id,edition,profile,first_seen,last_seen,first_seen_run_id,current_release_key)
 VALUES(NEW.source_namespace,NEW.scope,NEW.source_id,NEW.edition,NEW.profile,NEW.observed_at,NEW.observed_at,NEW.event_id,NEW.release_key)
 ON CONFLICT(source_namespace,scope,source_id,edition) DO NOTHING;
 INSERT INTO sentinel_release(artifact_id,immutable_release_id,version_label,observed_at,source_snapshot_ref)
 SELECT a.id,NEW.release_key,NEW.version_label,NEW.observed_at,NEW.source_ref FROM sentinel_artifact a
 WHERE a.source_namespace=NEW.source_namespace AND a.scope=NEW.scope AND a.source_id=NEW.source_id AND a.edition=NEW.edition
 ON CONFLICT(artifact_id,immutable_release_id) DO NOTHING;
 INSERT INTO sentinel_intake(release_id,created_at)
 SELECT r.id,NEW.observed_at FROM sentinel_release r JOIN sentinel_artifact a ON a.id=r.artifact_id
 WHERE a.source_namespace=NEW.source_namespace AND a.scope=NEW.scope AND a.source_id=NEW.source_id AND a.edition=NEW.edition
 AND r.immutable_release_id=NEW.release_key ON CONFLICT(release_id) DO NOTHING;
 -- Events register candidates but do not advance a complete inventory checkpoint or overwrite
 -- current_release_key for an existing artifact. Reconciliation verifies current identity.
END;
-- qep:statement
CREATE TABLE IF NOT EXISTS qep_release_decision (
 id TEXT PRIMARY KEY, case_id TEXT NOT NULL, case_revision INTEGER NOT NULL,
 release_id TEXT NOT NULL REFERENCES sentinel_release(id), record TEXT NOT NULL CHECK(json_valid(record)),
 FOREIGN KEY(case_id,case_revision) REFERENCES qep_case_event(case_id,revision),
 CHECK(json_extract(record,'$.kind') IS 'decision'),
 CHECK(json_extract(record,'$.id') IS id),
 CHECK(json_extract(record,'$.case_id') IS case_id),
 CHECK(json_extract(record,'$.decision_type') IN ('release_approval','override','reject','withdraw')),
 CHECK(json_extract(record,'$.scope') IS release_id),
 CHECK(length(json_extract(record,'$.approver_id'))>0),
 CHECK(length(json_extract(record,'$.reason'))>0)
);
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_release_decision_guard BEFORE INSERT ON qep_release_decision BEGIN
 SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM qep_current_case c WHERE c.case_id=NEW.case_id AND c.revision=NEW.case_revision
 AND c.release_id=NEW.release_id) THEN RAISE(ABORT,'decision must bind current case revision') END;
 SELECT CASE WHEN json_extract(NEW.record,'$.decision_type') IN ('release_approval','override') AND EXISTS(
 SELECT 1 FROM qep_current_case c WHERE c.case_id=NEW.case_id AND
 (json_extract(c.record,'$.critical_failure') IS NOT 0 OR json_array_length(c.record,'$.missing_evidence') IS NOT 0
 OR json_extract(c.record,'$.independent_assessment') IS NOT 1 OR json_extract(c.record,'$.score') IS NULL))
 THEN RAISE(ABORT,'critical or missing evidence veto') END;
 SELECT CASE WHEN json_extract(NEW.record,'$.decision_type')='release_approval' AND NOT EXISTS(
 SELECT 1 FROM qep_current_case c WHERE c.case_id=NEW.case_id AND json_extract(c.record,'$.state')='qualified')
 THEN RAISE(ABORT,'qualified case required') END;
 SELECT CASE WHEN json_extract(NEW.record,'$.decision_type')='override' AND
 (json_extract(NEW.record,'$.expires_at') IS NULL OR NOT EXISTS(
 SELECT 1 FROM qep_current_case c WHERE c.case_id=NEW.case_id AND json_extract(c.record,'$.state')='deficient'))
 THEN RAISE(ABORT,'override must be time bounded and noncritical deficient') END;
 SELECT CASE WHEN EXISTS(SELECT 1 FROM json_each(NEW.record,'$.evidence_ids') j WHERE NOT EXISTS(
 SELECT 1 FROM qep_evidence e WHERE e.id=j.value AND e.case_id=NEW.case_id AND e.release_id=NEW.release_id))
 THEN RAISE(ABORT,'decision evidence mismatch') END;
END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_development_event_update_guard BEFORE UPDATE ON qep_development_event BEGIN SELECT RAISE(ABORT,'append only lifecycle history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_development_event_delete_guard BEFORE DELETE ON qep_development_event BEGIN SELECT RAISE(ABORT,'append only lifecycle history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_release_decision_update_guard BEFORE UPDATE ON qep_release_decision BEGIN SELECT RAISE(ABORT,'append only lifecycle history'); END;
-- qep:statement
CREATE TRIGGER IF NOT EXISTS qep_release_decision_delete_guard BEFORE DELETE ON qep_release_decision BEGIN SELECT RAISE(ABORT,'append only lifecycle history'); END;
