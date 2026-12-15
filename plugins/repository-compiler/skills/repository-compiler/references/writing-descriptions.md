# Writing descriptions

Read this before writing the first batch of notes for a library.

A description is one sentence that tells a stranger what a resource is for and when they would reach for it. Whoever reads the catalog, whether that's the owner six months from now, a collaborator, or another AI deciding which file to open, has only that sentence to go on. The file name is already on the page, so the sentence has to say something the name doesn't.

## What a good one says

Say what the thing does or holds, for whom, and anything that sets it apart from its neighbors:

- Weak: "This is the README for the project." Better: "Explains how to install the compiler, run its four commands and add reviewed descriptions, with a worked notes example."
- Weak: "Character notes." Better: "Working notes on the narrator's family: who knew about the fire, how each of them talks, and questions the author has left open."
- Weak: "Level data file." Better: "Tile layout and enemy spawns for the flooded-archive level, read by the level loader at startup."
- Weak: "Utility functions." Better: "Helpers that normalize dates and currency in imported spreadsheets before they reach the reports."

Use the repository's own words. A novel's repository says "chapter draft," "story bible" or "cut scene," not "narrative asset." A research repository says "interview transcript," not "qualitative data artifact." If the files call a character by a nickname, so does the description.

## What it must stand on

Write only from files you actually opened in this session, and name the main one in `evidence`. An excerpt in the worklist is a starting clue, not evidence. If it's all you've seen, open the file before describing it.

Leave a note out rather than guess. A blank in the queue is honest. A confident wrong sentence gets copied into every catalog, index and AI summary built on the library. This matters most in creative work. Describe what a chapter or note is in the project, never what you imagine happens in it, and never settle a story question the files leave open.

Don't write notes for things the compiler couldn't read: archives, LFS files, submodules and unrecognized formats. Notes don't clear those flags anyway, and a description of an archive nobody opened is fiction.

Set `by` to whoever wrote the note: the model's name, or the person's name if they dictated it. If the person edits your sentence, `by` becomes theirs.

## Categories

`category` is optional and replaces the compiler's structural label (document, guide, code and so on) for that one resource. It's the way to give a repository categories shaped to its project. A novel might get "chapter draft," "story bible," "research" and "correspondence." A game might get "level," "sprite sheet," "dialogue" and "build tooling."

Only do this when the person wants it, and plan the whole vocabulary before tagging anything. Propose six to ten categories, agree on them, then apply them consistently. A category used once is noise. `notes.py check` lists the categories already in use and warns about one-offs. Leave `category` out when the compiler's label is already right.

## Batches and order

Work in batches of twenty to forty, so the person can read a batch and correct your direction before you've written two hundred more. Go in this order:

1. Records flagged "needs description" (`--scope needs-description`). `draft` already sorts them skills, guides and packages first, then documents, because those are where people start.
2. Extracted records whose excerpt is misleading or useless (`--scope extracted`), such as a license header, a list of links or a stray heading. Leave a good excerpt alone, or turn it into a proper sentence only if the person wants every record described.
3. Notes gone stale (`--scope stale`). The file changed after the note was written. Read the new version and write a new note. Copying the old sentence onto the new fingerprint defeats the protection.

Show the person each batch before merging it. They know what the files are for in ways the files don't say.

## The mechanics

`draft` writes a notes file with the right ids and fingerprints and an empty summary and `by` for each record. It points `evidence` at the entry file. Fill in what you can support and delete entries you can't.

`check` must say OK before you run `update`. It blocks on a wrong fingerprint, an unknown id, an extra field (only `summary`, `by`, `fingerprint`, `category` and `evidence` are accepted), an empty value, a placeholder, or a notes file stored inside the library folder. It warns about summaries over 280 characters, summaries of more than one sentence, and summaries that only repeat the name.

Keep the notes file outside the library. After `update`, the library's own enrichment.json holds every accepted note, so it becomes the saved copy. Pass it as `--enrichment` when rebuilding from scratch.

A note never changes the source files. It changes only the summary, basis, status and, if given, the category of that record in the library.
