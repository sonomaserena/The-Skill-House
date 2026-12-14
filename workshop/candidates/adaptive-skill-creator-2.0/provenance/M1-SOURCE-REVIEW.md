# M1 source review and implementation disposition

Reviewed the exact upstream files and license text at the M0 publisher pins. The official source comparison in M0 is retained. The selected upstream directories contain license files but no separate NOTICE in their recorded file inventories. The two Apache-2.0 license texts are retained alongside this review. M1 independently implements the selected mechanisms, without vendoring or executing either upstream script or copying their placeholder templates. Common format field names, file conventions and functional behavior are used for compatibility. Existing House code is reused for constants, credential patterns and deterministic ZIP writing.

| Source and pin | Mechanism, dependency and safety review | M1 disposition |
| --- | --- | --- |
| OpenAI init_skill.py at 49f948f | argparse, re, sys, pathlib and sibling YAML generator; creates folders/files and placeholder templates; normalizes input names | Reconstructed explicit authored build, strict slug and no overwrite, no placeholders |
| OpenAI generate_openai_yaml.py at 49f948f and openai_yaml.md | PyYAML, stdlib, interface allowlist, short description bounds, icon paths and explicit invocation; filesystem output | Reconstructed deterministic quoted metadata, no tool dependency provisioning |
| OpenAI quick_validate.py at 49f948f | PyYAML, regex, file reads; shallow frontmatter validation | Shared House constants, strict YAML/identity/links and scope checks |
| Anthropic quick_validate.py at c82f95b | PyYAML, regex, optional compatibility; shallow checks | Same unified validator; no separate validator |
| Anthropic package_skill.py at c82f95b | zipfile, fnmatch, pathlib, sibling quick validator; writes archive, silently skips excluded paths and uses source timestamps | Reuse House ZIP writer after explicit file membership, hash checks and isolated byte snapshot; reject extras instead of silently dropping them |

No selected construction component requires network, subprocess model calls, HTTP serving, or paid API. No upstream code executed; no new dependency beyond House requirements. The Anthropic runner, viewer and other evaluation components are outside M1. Exact file identities and publisher URLs remain in [archives.json](archives.json) and the [adoption map](ADOPTION-MAP.md). License copies are [OpenAI](OPENAI-LICENSE.txt) and [Anthropic](ANTHROPIC-LICENSE.txt). License inclusion does not certify rights to arbitrary future resource content.
