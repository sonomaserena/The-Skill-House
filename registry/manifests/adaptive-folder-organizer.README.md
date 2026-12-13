# Adaptive Folder Organizer

Hand Claude a messy project (zipped folder or loose files) and get back a new ZIP where everything lives in folders that make sense for *that* project, and every file has a name that says what it is.

**How it thinks.** Claude reads the files themselves, including Word, PDF, Markdown, text, spreadsheets and slides, and decides the structure and names like an editor would. A bundled Python engine does the physical work. It checks every decision, refuses anything unsafe, never overwrites, never edits a file's contents, and verifies every file byte-for-byte before handing the ZIP back. Your original is never touched.

**It remembers.** The organized project carries a small hidden `.organizer` folder with its layout and naming rules. Next time, drop new files anywhere, zip the folder, and hand it back. Claude recognizes the project, keeps everything already in place, and files only the new arrivals under the same rules. `.organizer/organization_guide.md` explains the scheme in plain words.

**It asks before anything consequential:** dropping Mac/Windows clutter files, moving files that other files link to, or changing a layout you already approved.

No server, no account, no setup. It runs in Claude's own workspace.
