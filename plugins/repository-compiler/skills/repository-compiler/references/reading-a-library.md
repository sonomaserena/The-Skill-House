# Reading a library

Read this when you're answering questions about a compiled library, or before writing descriptions for one.

Read the small files first and open the large ones only for what the question needs. In a big repository, inventory.json and registry.json can run to many megabytes.

## The files

| File | What it holds | When to open it |
| --- | --- | --- |
| START.md | Commit compiled, headline counts, how to search | Always first. It names the commit the library describes. |
| CATALOG.md, COLLECTIONS.md | Every resource by category, and by collection when the repository has them | Browsing, and "what kinds of things are in here?" |
| index.json | Category → list file under categories/ | Choosing one small JSON list instead of the whole registry |
| `categories/*.json`, `categories/*.md` | Resources in one category | Most questions about one kind of thing |
| registry.json, registry.yaml | Every resource record (the two files hold the same content) | Looking up a record by id, or joining across categories |
| inventory.json | Every tracked file: path, Git mode, object id, size, kind, `resource_id`, role (entrypoint or support) | Finding which files belong to a resource, or what a path is |
| duplicates.json | Groups of byte-identical files, with every path kept | "Do we have copies of this?" |
| review.json, REVIEW.md | Records with open flags | Before trusting a description, and for planning description work |
| VERIFICATION.md, verification.json | Coverage counts and the checks that passed | "Is this library complete and current?" |
| enrichment.json | Every description note the library has accepted | Seeing what's already been written, and recovery |
| .repository-compiler.json | Hidden manifest of output checksums | Never edit it. Its presence marks a folder as a library. |

## A record

Each resource in registry.json has an `id` (stable across builds while the path and history hold), `path` (the entry file, or a folder for a group of support files), `title`, `kind` (skill, guide, package, document, archive, code, support-set, external and so on), `category`, `files` (how many files belong to it), `summary`, `basis`, `status`, `issues` and `fingerprint`.

How much to trust a summary depends on two fields:

- `basis` says where the summary came from. "enrichment" means someone wrote a note. "source metadata" means it's the description field in the file's own frontmatter or manifest. "source excerpt" means it's the first readable lines, often a link list, a license header or a stray heading. "structure only" means there's no text at all. A Skills Book basis appears only for A Common Place.
- `status` is "described" (a note was accepted), "extracted" (raw source text nobody has reviewed), or "review" (open flags).

An extracted summary is a quotation, not a description. Say so when you rely on one.

To list the files in a resource, filter inventory.json for entries whose `resource_id` equals the record's `id`. Read the files themselves at the commit named in START.md. If the working copy has moved on since then, the files may differ from what the library describes.

## Answering questions

Answer from the library, then check against the source when it matters. "Where is the character bible?" can be answered from the catalog. "What does the character bible say about the narrator's mother?" needs the file itself. The library tells you where it is, not what it says.

Be plain about the edges. The library covers committed files at one commit. It never looks inside archives, LFS payloads or submodules, and it only knows external links named in the root README. If the person asks about something it couldn't see, say so, rather than reporting that it isn't there.

## Is it current?

Compare the commit in START.md with the repository's current commit. If they differ, run `update` before trusting the library for anything recent. To prove a library hasn't been tampered with, run `check` against the same commit:

```sh
python3 -m compiler check REPO --ref COMMIT_FROM_START_MD -o LIBRARY
```

A library committed inside the repository has to be copied out to a scratch folder first, because the output can't sit inside the source.
