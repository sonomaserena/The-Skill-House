# decisions.json format

The only file the reasoning layer writes. The engine treats every value as a proposal and validates it.

```json
{
  "project_label": "Hollow Creek",
  "project_type": "novel in progress",
  "naming_policy": {
    "style": "Title Case with spaces",
    "chapters": "Chapter NN - short title (two-digit numbers so they sort)",
    "versions": "competing drafts keep v1/v2 in date order; nothing declared final without the author",
    "characters": "Full Name - Profile",
    "dates": "YYYY-MM-DD when a date matters"
  },
  "folders": [
    {"path": "Hollow Creek/Manuscript", "purpose": "Chapter drafts, in reading order"},
    {"path": "Hollow Creek/Characters", "purpose": "Character sheets and profiles"}
  ],
  "moves": [
    {"from": "Hollow Creek/misc/ada notes.docx",
     "to": "Hollow Creek/Characters/Ada Thornbury - Profile.docx",
     "reason": "Character sheet for Ada Thornbury",
     "confidence": "high"},
    {"index": 14, "to": "Hollow Creek/Notes/notes (from second copy).txt", "reason": "…", "confidence": "medium"}
  ],
  "protect": ["Hollow Creek/Website/"],
  "drop_system_files": false
}
```

## Fields

| Field | Required | Notes |
| --- | --- | --- |
| `project_label` | initial: yes | Human name, also used for the output ZIP name. Maintenance keeps the stored label if omitted. |
| `project_type` | no | Short free text ("novel in progress", "reporting archive", "grant application"). |
| `naming_policy` | initial: yes | Free-form object of short rules in plain words. Stored as the approved convention and shown in the guide. In maintenance, omit it to keep the stored policy. |
| `folders` | initial: yes | Full paths (include the wrapper folder) plus a one-line purpose. In maintenance, omit to keep the approved scheme. Include it only when the owner agreed to change the scheme, because a changed scheme bumps the policy version. |
| `moves` | yes | One entry per file to move or rename. `from` is the exact path from the survey. Use `index` instead when two entries share a path. `to` is the full destination path including file name, or a folder path ending in `/` to keep the current name. Files not listed stay exactly where they are. |
| `reason` | recommended | One plain sentence, shown in the preview and stored in the change plan. |
| `confidence` | recommended | `high`, `medium` or `low`. Low is always sent to review. |
| `protect` | no | Paths or folder prefixes that must never move (owner request). Stored permanently. |
| `drop_system_files` | no | `true` only after the owner agrees. Applies only to `__MACOSX/`, `.DS_Store`, `Thumbs.db`, `desktop.ini`, `._*`, `~$*`. Still listed for review. |

## What the engine does with it

- Cleans names for portability (`:` → ` - `; strips `<>"?*|`, control characters, trailing dots and spaces; NFC Unicode; caps over-long names). Tell the owner if a name was altered.
- Refuses: unknown sources, extension changes, absolute or `..` paths, writing into `.organizer/`, reserved Windows names.
- Flags for review: moving protected or linked files, moving files placed under last time's approved layout, low confidence, name collisions (resolved as `Name (2).ext`, never overwritten), and system clutter drops.
- Folders emptied by the moves are not recreated. Originally empty folders are kept.
