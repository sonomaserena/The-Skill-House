# Gateway 01 — Authenticated Scholarly Tools

The existing connected Research Architect MCP Gateway app at `https://research-architect-mcp.onrender.com/mcp` exposes seven read-only tools; use **actual host-returned function definitions** rather than invoking URLs directly. OAuth is handled by ChatGPT and Auth0. Do not embed, request, or store access tokens/API keys in skill files or user chat.

| Tool | Inputs / bounds | Purpose | Limits |
| --- | --- | --- | --- |
| `search_openalex_works` | `query`, `limit` (default 10), `page` (default 1), optional `year_from`, `year_to` | Scholarly discovery, titles/authors/DOI/date/source | OpenAlex indexing, not full text or proof of peer review; bounded pagination |
| `lookup_openalex_doi` | `doi` | Find OpenAlex work by DOI | Metadata only |
| `search_openalex_authors` | `name`, `limit` (default 8) | Identity/ORCID/affiliation candidates | Author disambiguation is manual; same-name collision risk |
| `search_crossref_works` | `query`, `limit` (default 10), `offset` (default 0) | Bibliographic discovery and DOI finding | Deposit quality varies; bounded offsets |
| `lookup_crossref_doi` | `doi` | Deposited bibliographic details, dates, relations, correction signals | Absence of a correction signal does not prove no correction |
| `search_europe_pmc` | `query`, `limit` (default 10), `cursor` (`*` default) | Life sciences, PMCID, abstract excerpts, full-text indicators | Query syntax/index scope matter; full-text flag does not mean it has been read |
| `crosscheck_publication_doi` | `doi` | Compare Crossref and OpenAlex for same DOI | Agreement only confirms cross-index consistency, not peer review/validity |

**Operational pattern**: user task → select relevant sources → bounded discovery → dedupe by DOI / stable ID → cross-check key items via Crossref/OpenAlex → verify canonical publisher and full-text claims through appropriate available tools → evidence-calibrated answer.

For time-sensitive, policy, legal, books, archives, Indigenous history, genealogy, grey literature and unindexed cultural sources, use relevant external search or archives where available, and explicitly identify the gateway's coverage limitations. Do not use Europe PMC merely to get a third database for unrelated fields.

If the user asks for five sources, return up to five **genuine** relevant results. Prefer smaller high-quality lists over padding. Provide title, author(s), date, source, stable DOI link when present, indexed metadata URL when available, access status, and relevance. Never manufacture missing data. Add [PEER REVIEW UNVERIFIED] when the index does not establish that property.

**Connection test**: The gateway was previously observed retrieving records through OpenAlex and Europe PMC and verifying a DOI across OpenAlex/Crossref. Prior successful tests do not guarantee current connection or that every tool remains available. Perform current-task tool calls and report any failures.
