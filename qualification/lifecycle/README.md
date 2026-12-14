# QEP development lifecycle integration

## Universal policy

Every newly created or substantively changed owned skill or plugin must enter QEP at creation/update, before release. A development merge or test archive is allowed while qualification is pending; neither is permission to publish or install. Keep legacy baseline historical; no retroactive score. Treat uncertain changes as substantive. M5 remains the operational release gate.

## Event-driven path

- The existing Validate workflow compares exact package trees from the base and head commits, including new registered founder-owned skills and plugin repository candidates. It emits a public-safe candidate event artifact and fails on invalid inventory/tree data. No private records, credentials or source snapshots are sent to public CI.
- In an authorized development session, read the event artifact or reproduce the exact comparison; check the current Git commit and package identity. For a Plugin Creator create/update, obtain the returned immutable release ID and stable ID, verify the current release, and form the equivalent event. Do not substitute a Git tree or ZIP hash for a native installed plugin release. A catalog plugin candidate is a separate namespace.
- Add observed_at UTC and pass the event to event_statement in service.py; send the returned parameterized statement to the authenticated private D1 registry. The transaction opens Sentinel intake and the M2 blocked gate; M3 activates on finalized deficient outcomes. Replay is idempotent. Never send a partial event snapshot as a full inventory or advance the reconciliation checkpoint.
- Check private readback. If access or delivery fails, explicitly report the pending event and use the existing Sentinel reconciliation runbook. No extra scheduled task. Public CI produces events automatically but does not have an authenticated private consumer; hands-free push-to-D1 delivery is not established. No public endpoint or secret provisioning.

## Preflight and release

Apply the [Preflight extension candidate](preflight-extension.md). Use the existing Plugin Development Preflight structural validator first; exact-release QEP status is an additional gate. A static pass is not release eligibility. Before a real publication, installation or update, read the private case with read_status and obtain explicit release-specific owner approval. A blocked, unknown, stale or unassessed result must prevent release. Test ZIP generation is not publication. Native Plugin Creator and external upload UI cannot be intercepted by repository code. Do not claim a platform-enforced gate. Require the existing Validate check for repository development; branch rule changes are not assumed. Owner approval to develop this subsystem does not approve any artifact release. Supported local release runners can use the read-only CLI `python -m qualification.lifecycle.release_check` with the private SQLite registry, exact namespace/scope/source ID/edition/release key and observed static verdict. An authorized D1 session uses `status_statement` and `project_status` on one query snapshot, then `require_release`; the transport must verify identity and source freshness. Do not publish or install based on the CLI alone. A local test archive is not a release.

## Mux readiness

Resolve an exact stable identity in the correct source namespace and the actual immutable release ID, then read private QEP status through the authorized read-only query/adapter. Distinguish qualification, host availability, deployment, release approval and evidence date. Unknown remains unknown. No directory writes, name-based joins, auto-synchronization or private record disclosure. The read_status result is a projection, not an authority to execute.

## Exceptions

Record an immutable M0 decision bound to the exact release and current case revision. Explicit authenticated owner identity must be verified by the calling session; a string in a record is not authentication. Noncritical deficient cases with complete independent evidence may receive an explicit time-bounded override. Preserve the underlying score and deficiency. No critical, missing-evidence, safety or platform exception. Review-trigger exceptions require fresh explicit decision before release; time expiry and withdrawal/rejection fail closed. Do not backfill historical waivers. This conservative implementation requires expiry even if the general standard also permits review triggers.

## Verification

Use synthetic tests for event intake, duplicate prevention, checkpoint preservation, approval, expiry, withdrawal and critical veto. No real release or agent is authorized here. Actual external host enforcement, installed Charter/Mux/Preflight candidate adoption, automatic private event delivery and M1–M3 operational gaps remain tracked for M5.
