# Changelog

## 0.2.0

The plan progress log is no longer a file on the plan branch. It is kept through the project's progress command (named in the project's `AGENTS.md`, as the interpreter is): `append` adds an entry, `show` reads the log. Executors and remediators only append and never read it; the orchestrator, reviewers and the map steward read it with `show`. The steward's closing commit no longer deletes a log file. A project adds a "Progress log:" line naming its command (see `docs/templates/AGENTS.md`).

## 0.1.3

The map skill's tools pin moves to suite v0.20261213.0 (`tools.py pin latest`): `dev-pod` 0.7.0, `needs-you` 0.3.4 and the new `fomo-agents` 0.2.1; the other tools unchanged. A project that takes its pin from this package no longer moves back to an older suite.

## 0.1.2

The PM skill: another session's question in the Needs you list is referred to, and settled, by the key the list shows; the PM asks it only when that session cannot reach the list, and relays the owner's answer to that session to settle.

## 0.1.1

PI subagents now see the package's skills: every agent sets `inheritSkills: true`, which `pi-subagents` reads (Claude Code and OpenCode ignore it).

## 0.1.0

The workflow package: ten `efiongs-fomo-*` skills and eight agents, one file each, with the Linear and pages clients, the map launcher and the document templates. First release of this repository.
