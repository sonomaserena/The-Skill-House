-- QEP M1 private storage. Deploy only to an authenticated private database.
-- qep:statement
CREATE TABLE IF NOT EXISTS sentinel_checkpoint (
  source_namespace TEXT NOT NULL, scope TEXT NOT NULL, revision INTEGER NOT NULL CHECK(revision>=1),
  last_success_at TEXT NOT NULL, inventory_ref TEXT NOT NULL,
  PRIMARY KEY(source_namespace,scope)
);
-- qep:statement
CREATE TABLE IF NOT EXISTS sentinel_artifact (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))), source_namespace TEXT NOT NULL,
  scope TEXT NOT NULL, source_id TEXT NOT NULL, edition TEXT NOT NULL,
  profile TEXT CHECK(profile IN ('standalone_skill','skills_only_plugin','mcp_enabled_plugin')),
  first_seen TEXT NOT NULL, last_seen TEXT NOT NULL, first_seen_run_id TEXT NOT NULL, current_release_key TEXT NOT NULL,
  UNIQUE(source_namespace,scope,source_id,edition)
);
-- qep:statement
CREATE TABLE IF NOT EXISTS sentinel_release (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))), artifact_id TEXT NOT NULL REFERENCES sentinel_artifact(id),
  immutable_release_id TEXT NOT NULL, version_label TEXT, observed_at TEXT NOT NULL,
  source_snapshot_ref TEXT NOT NULL, UNIQUE(artifact_id,immutable_release_id)
);
-- qep:statement
CREATE TABLE IF NOT EXISTS sentinel_intake (
  release_id TEXT PRIMARY KEY REFERENCES sentinel_release(id),
  standard_version TEXT NOT NULL DEFAULT '1.0', state TEXT NOT NULL DEFAULT 'discovered',
  created_at TEXT NOT NULL
);
-- qep:statement
CREATE TABLE IF NOT EXISTS sentinel_notification (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))), dedupe_key TEXT NOT NULL UNIQUE,
  source_namespace TEXT NOT NULL, scope TEXT NOT NULL, exception_type TEXT NOT NULL,
  release_id TEXT REFERENCES sentinel_release(id), created_at TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','sent','failed','suppressed')),
  attempts INTEGER NOT NULL DEFAULT 0, last_attempt_at TEXT
);
-- qep:statement
CREATE TABLE IF NOT EXISTS sentinel_run (
  id TEXT PRIMARY KEY, source_namespace TEXT NOT NULL, scope TEXT NOT NULL,
  started_at TEXT NOT NULL, expected_revision INTEGER NOT NULL CHECK(expected_revision>=0),
  coverage_status TEXT NOT NULL CHECK(coverage_status IN ('complete','partial','blocked')),
  inventory_ref TEXT NOT NULL, snapshot TEXT NOT NULL CHECK(json_valid(snapshot) AND json_type(snapshot)='array'),
  gap_code TEXT, inventory_count INTEGER, new_count INTEGER, changed_count INTEGER,
  CHECK((coverage_status='complete' AND gap_code IS NULL) OR (coverage_status!='complete' AND gap_code IS NOT NULL))
);
-- qep:statement
CREATE TRIGGER IF NOT EXISTS sentinel_reconcile AFTER INSERT ON sentinel_run BEGIN
  SELECT CASE WHEN NEW.expected_revision != COALESCE((SELECT revision FROM sentinel_checkpoint
    WHERE source_namespace=NEW.source_namespace AND scope=NEW.scope),0)
    THEN RAISE(ABORT,'stale checkpoint: reread and retry') END;
  SELECT CASE WHEN EXISTS(SELECT 1 FROM json_each(NEW.snapshot) j WHERE
    json_type(j.value)!='object' OR COALESCE(json_extract(j.value,'$.source_id'),'')=''
    OR COALESCE(json_extract(j.value,'$.edition'),'')='' OR COALESCE(json_extract(j.value,'$.release_key'),'')='')
    THEN RAISE(ABORT,'invalid observation') END;
  SELECT CASE WHEN EXISTS(SELECT 1 FROM json_each(NEW.snapshot) j GROUP BY
    json_extract(j.value,'$.source_id'),json_extract(j.value,'$.edition') HAVING count(*)>1)
    THEN RAISE(ABORT,'duplicate artifact observation') END;
  UPDATE sentinel_run SET inventory_count=json_array_length(NEW.snapshot),
    new_count=CASE WHEN NEW.coverage_status='complete' AND NEW.expected_revision>0 THEN
      (SELECT count(*) FROM json_each(NEW.snapshot) j WHERE NOT EXISTS(SELECT 1 FROM sentinel_artifact a
      WHERE a.source_namespace=NEW.source_namespace AND a.scope=NEW.scope AND a.source_id=json_extract(j.value,'$.source_id') AND a.edition=json_extract(j.value,'$.edition'))) ELSE 0 END,
    changed_count=CASE WHEN NEW.coverage_status='complete' AND NEW.expected_revision>0 THEN
      (SELECT count(*) FROM json_each(NEW.snapshot) j JOIN sentinel_artifact a ON a.source_namespace=NEW.source_namespace
      AND a.scope=NEW.scope AND a.source_id=json_extract(j.value,'$.source_id') AND a.edition=json_extract(j.value,'$.edition')
      WHERE a.current_release_key!=json_extract(j.value,'$.release_key')) ELSE 0 END
    WHERE id=NEW.id;
  INSERT INTO sentinel_artifact(source_namespace,scope,source_id,edition,profile,first_seen,last_seen,first_seen_run_id,current_release_key)
    SELECT NEW.source_namespace,NEW.scope,json_extract(j.value,'$.source_id'),json_extract(j.value,'$.edition'),
    json_extract(j.value,'$.profile'),NEW.started_at,NEW.started_at,NEW.id,json_extract(j.value,'$.release_key')
    FROM json_each(NEW.snapshot) j WHERE NEW.coverage_status='complete'
    ON CONFLICT(source_namespace,scope,source_id,edition) DO NOTHING;
  INSERT INTO sentinel_release(artifact_id,immutable_release_id,version_label,observed_at,source_snapshot_ref)
    SELECT a.id,json_extract(j.value,'$.release_key'),json_extract(j.value,'$.version_label'),NEW.started_at,NEW.inventory_ref
    FROM json_each(NEW.snapshot) j JOIN sentinel_artifact a ON a.source_namespace=NEW.source_namespace AND a.scope=NEW.scope
    AND a.source_id=json_extract(j.value,'$.source_id') AND a.edition=json_extract(j.value,'$.edition')
    WHERE NEW.coverage_status='complete' ON CONFLICT(artifact_id,immutable_release_id) DO NOTHING;
  INSERT INTO sentinel_intake(release_id,created_at)
    SELECT r.id,NEW.started_at FROM sentinel_release r JOIN sentinel_artifact a ON a.id=r.artifact_id
    JOIN json_each(NEW.snapshot) j ON a.source_id=json_extract(j.value,'$.source_id') AND a.edition=json_extract(j.value,'$.edition')
    AND r.immutable_release_id=json_extract(j.value,'$.release_key')
    WHERE a.source_namespace=NEW.source_namespace AND a.scope=NEW.scope AND NEW.coverage_status='complete'
    AND NEW.expected_revision>0 AND (a.first_seen_run_id=NEW.id OR a.current_release_key!=r.immutable_release_id)
    ON CONFLICT(release_id) DO NOTHING;
  INSERT INTO sentinel_notification(dedupe_key,source_namespace,scope,exception_type,release_id,created_at)
    SELECT 'release:'||r.id,NEW.source_namespace,NEW.scope,'qualification_pending',r.id,NEW.started_at
    FROM sentinel_intake i JOIN sentinel_release r ON r.id=i.release_id JOIN sentinel_artifact a ON a.id=r.artifact_id
    WHERE a.source_namespace=NEW.source_namespace AND a.scope=NEW.scope AND NEW.coverage_status='complete'
    ON CONFLICT(dedupe_key) DO NOTHING;
  INSERT INTO sentinel_notification(dedupe_key,source_namespace,scope,exception_type,created_at)
    SELECT 'failure:'||json_array(NEW.source_namespace,NEW.scope,NEW.gap_code,NEW.expected_revision),
    NEW.source_namespace,NEW.scope,NEW.gap_code,NEW.started_at WHERE NEW.coverage_status!='complete'
    ON CONFLICT(dedupe_key) DO NOTHING;
  INSERT INTO sentinel_notification(dedupe_key,source_namespace,scope,exception_type,created_at)
    SELECT 'missing:'||a.id||':'||a.current_release_key,NEW.source_namespace,NEW.scope,'previous_artifact_missing',NEW.started_at
    FROM sentinel_artifact a WHERE a.source_namespace=NEW.source_namespace AND a.scope=NEW.scope AND NEW.coverage_status='complete'
    AND NOT EXISTS(SELECT 1 FROM json_each(NEW.snapshot) j WHERE a.source_id=json_extract(j.value,'$.source_id') AND a.edition=json_extract(j.value,'$.edition'))
    ON CONFLICT(dedupe_key) DO NOTHING;
  UPDATE sentinel_artifact SET current_release_key=(SELECT json_extract(j.value,'$.release_key') FROM json_each(NEW.snapshot) j
    WHERE source_id=json_extract(j.value,'$.source_id') AND edition=json_extract(j.value,'$.edition')),
    last_seen=NEW.started_at WHERE source_namespace=NEW.source_namespace AND scope=NEW.scope AND NEW.coverage_status='complete'
    AND EXISTS(SELECT 1 FROM json_each(NEW.snapshot) j WHERE source_id=json_extract(j.value,'$.source_id') AND edition=json_extract(j.value,'$.edition'));
  INSERT INTO sentinel_checkpoint(source_namespace,scope,revision,last_success_at,inventory_ref)
    SELECT NEW.source_namespace,NEW.scope,NEW.expected_revision+1,NEW.started_at,NEW.inventory_ref WHERE NEW.coverage_status='complete'
    ON CONFLICT(source_namespace,scope) DO UPDATE SET revision=excluded.revision,last_success_at=excluded.last_success_at,inventory_ref=excluded.inventory_ref;
END;
