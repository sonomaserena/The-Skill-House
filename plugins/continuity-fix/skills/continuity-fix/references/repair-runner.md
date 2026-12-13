# Launch a mechanical repair

Use the packaged [Python runner](../scripts/repair.py) on reviewed UTF-8 text files. Work in a private scratch area. Stage exact source bytes and independently prepare the intended corrected copies from the settled ledger entries. Inspect the before/after diff, including line endings. Compute SHA-256 of both byte streams. Only a reviewed target supplies the expected output hash. Skip sealed files altogether if the execution environment cannot isolate their protected sections. Never emit a diff whose surrounding context could expose sealed material; in that case use a safe native edit and redacted verification instead.

Make one JSON array of jobs. Each object has path (project-relative), before_sha256, after_sha256 and edits. Each edit supplies old and new exact text, including enough surrounding context to be unique. All edits refer to the original text. Exclude no-op files; if none remain, record a clean audit. Keep the plan and diffs within the authorized environment.

Create the job launcher from these commands using the actual trusted runner and paths, correctly quoted for the shell. If the bundled script is exposed as a resource, materialize it in scratch first. Never run a same-named script from the project under review.

    python3 repair.py plan.json source
    python3 repair.py plan.json source --output corrected
    python3 repair.py plan.json corrected

Stop on a failed command. The first invocation previews. The second validates every job and publishes a fresh directory containing only the reviewed target files, preserving path structure. The third should report zero edits. The source files are untouched. Choose a fresh output directory under an existing private parent, outside the source tree; preserve any previous output. In Git, use the staged copies to prepare the diff against the pinned base, preserving modes and unrelated changes. The runner cannot push, handle rich formats, determine canon or resolve a stale file. For connector-only environments use equivalent exact-version native edits and read-back, or deliver reviewed copies/diff and state which step remains.
