# Repository Compiler plugin

A companion to the [Repository Compiler](https://github.com/sonomaserena/Repository-Compiler). It's one skill: it runs the compiler wherever Git and Python are available, reads the libraries the compiler produces, writes the descriptions the compiler can't, and adds a library to a repository with your go-ahead.

It's a skills-only plugin with no MCP server and no hosted service. The engine ships unchanged inside the skill (see `skills/repository-compiler/scripts/ENGINE.md`). Whether ChatGPT can run it in a chat depends on whether that environment has the `git` program. The bundled `runtime_check.py` answers that in a second. Where it can't, the skill sends the run to Codex, Claude Code, your own computer, or the compiler's own GitHub Actions workflow.

## Layout

```text
plugin.json                      shared manifest (agent-plugins schema, OpenAI extension)
.codex-plugin/plugin.json        Codex / ChatGPT manifest
skills/repository-compiler/
  SKILL.md                       the skill
  agents/openai.yaml             ChatGPT display metadata
  references/                    reading a library, writing descriptions, adding to a repository
  scripts/runtime_check.py       can the compiler run here, on this repository?
  scripts/notes.py               draft and check description notes in the compiler's format
  scripts/compiler/              the engine, byte-identical to Repository-Compiler 80c9ac6
  scripts/ENGINE.md              engine pin and blob IDs
```

## Status

This is a development build, version 0.1.0. It hasn't been qualified, approved or released. The helper scripts and the engine were exercised outside ChatGPT. Whether ChatGPT loads the skill and can run it in a chat hasn't been tested.
