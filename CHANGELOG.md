# Changelog

## 5.5.1

suite v0.20270101.6 -> v0.20270102.0
ci-box 1.19.0 -> 1.19.0
cistore 0.14.0 -> 0.14.1
dev-pod 2.9.0 -> 2.9.0
fomo 0.3.4 -> 0.3.4
fomo-agents 2.4.1 -> 2.4.1
go-starts 0.1.1 -> 0.1.1
hooks 0.1.3 -> 0.1.3
job-runner 0.6.0 -> 0.6.0
landing 1.14.1 -> 1.14.1
linear 0.6.1 -> 0.6.1
map-caretaker 0.7.1 -> 0.7.1
map-check 1.10.2 -> 1.10.2
model-use 0.6.0 -> 0.6.0
monitor 0.17.0 -> 0.17.0
needs-you 0.8.0 -> 0.8.0
pages 0.3.1 -> 0.3.1
plan 0.6.1 -> 0.6.1
pm-check 0.3.1 -> 0.3.1
pod-check 0.1.8 -> 0.1.8
pod-login 0.3.2 -> 0.3.2
pod-pool 0.23.0 -> 0.23.0
progress 0.4.1 -> 0.4.1
quality 0.5.1 -> 0.5.1
release 0.2.2 -> 0.2.2
review 1.10.0 -> 1.10.0

## 5.5.0

A quick fix skips refinement and nothing else.

* It starts with a short impact scan and a short plan, and asks the owner when a condition does not hold or its only real try needs the owner or money.
* It is tried for real, gets the branch review a plan of the same kind gets (so a code change now costs one paid review run), and keeps a progress log.

## 5.4.1

suite v0.20270101.5 -> v0.20270101.6
ci-box 1.19.0 -> 1.19.0
cistore 0.14.0 -> 0.14.0
dev-pod 2.9.0 -> 2.9.0
fomo 0.3.4 -> 0.3.4
fomo-agents 2.4.1 -> 2.4.1
go-starts 0.1.1 -> 0.1.1
hooks 0.1.3 -> 0.1.3
job-runner 0.6.0 -> 0.6.0
landing 1.14.0 -> 1.14.1
linear 0.6.1 -> 0.6.1
map-caretaker 0.7.0 -> 0.7.1
map-check 1.10.2 -> 1.10.2
model-use 0.6.0 -> 0.6.0
monitor 0.17.0 -> 0.17.0
needs-you 0.8.0 -> 0.8.0
pages 0.3.1 -> 0.3.1
plan 0.6.1 -> 0.6.1
pm-check 0.3.1 -> 0.3.1
pod-check 0.1.8 -> 0.1.8
pod-login 0.3.2 -> 0.3.2
pod-pool 0.23.0 -> 0.23.0
progress 0.4.1 -> 0.4.1
quality 0.5.1 -> 0.5.1
release 0.2.2 -> 0.2.2
review 1.9.0 -> 1.10.0

## 5.4.0

Agents act on, report and file only the findings that matter. One guide, `skills/efiongs-fomo-quality/references/findings.md`, holds the impact and likelihood scales, what passes, the proof rules and the `Finding:` line. They replace the old rule for small faults: no agent files an issue for an incidental finding on its own.

A new read-only agent, `efiongs-fomo-fact-checker`, checks the proof of a session's own findings. Add its two model lines to your project's own `factory.toml`, else it runs on each harness's default model:

```toml
[agents.claude.models]
efiongs-fomo-fact-checker = "haiku"

[agents.opencode.models]
efiongs-fomo-fact-checker = "openai/gpt-6-luna"
```

## 5.3.18

suite v0.20270101.4 -> v0.20270101.5
ci-box 1.18.0 -> 1.19.0
cistore 0.13.0 -> 0.14.0
dev-pod 2.8.0 -> 2.9.0
fomo 0.3.4 -> 0.3.4
fomo-agents 2.4.1 -> 2.4.1
go-starts 0.1.1 -> 0.1.1
hooks 0.1.3 -> 0.1.3
job-runner 0.5.0 -> 0.6.0
landing 1.13.0 -> 1.14.0
linear 0.6.1 -> 0.6.1
map-caretaker 0.6.0 -> 0.7.0
map-check 1.10.2 -> 1.10.2
model-use 0.5.0 -> 0.6.0
monitor 0.16.0 -> 0.17.0
needs-you 0.7.0 -> 0.8.0
pages 0.3.1 -> 0.3.1
plan 0.6.1 -> 0.6.1
pm-check 0.3.1 -> 0.3.1
pod-check 0.1.8 -> 0.1.8
pod-login 0.3.2 -> 0.3.2
pod-pool 0.22.0 -> 0.23.0
progress 0.4.1 -> 0.4.1
quality 0.5.1 -> 0.5.1
release 0.2.2 -> 0.2.2
review 1.8.0 -> 1.9.0

## 5.3.17

suite v0.20270101.3 -> v0.20270101.4
ci-box 1.17.0 -> 1.18.0
cistore 0.12.1 -> 0.13.0
dev-pod 2.7.1 -> 2.8.0
fomo 0.3.4 -> 0.3.4
fomo-agents 2.4.1 -> 2.4.1
go-starts 0.1.1 -> 0.1.1
hooks 0.1.3 -> 0.1.3
job-runner 0.4.6 -> 0.5.0
landing 1.12.2 -> 1.13.0
linear 0.6.1 -> 0.6.1
map-caretaker 0.5.8 -> 0.6.0
map-check 1.10.2 -> 1.10.2
model-use 0.4.2 -> 0.5.0
monitor 0.15.1 -> 0.16.0
needs-you 0.6.1 -> 0.7.0
pages 0.3.1 -> 0.3.1
plan 0.6.1 -> 0.6.1
pm-check 0.3.1 -> 0.3.1
pod-check 0.1.8 -> 0.1.8
pod-login 0.3.2 -> 0.3.2
pod-pool 0.21.1 -> 0.22.0
progress 0.4.1 -> 0.4.1
quality 0.5.1 -> 0.5.1
release 0.2.2 -> 0.2.2
review 1.7.1 -> 1.8.0

## 5.3.16

suite v0.20270101.2 -> v0.20270101.3
ci-box 1.16.2 -> 1.17.0
cistore 0.12.0 -> 0.12.1
dev-pod 2.7.0 -> 2.7.1
fomo 0.3.3 -> 0.3.4
fomo-agents 2.4.0 -> 2.4.1
go-starts 0.1.0 -> 0.1.1
hooks 0.1.2 -> 0.1.3
job-runner 0.4.5 -> 0.4.6
landing 1.12.1 -> 1.12.2
linear 0.6.0 -> 0.6.1
map-caretaker 0.5.7 -> 0.5.8
map-check 1.10.1 -> 1.10.2
model-use 0.4.1 -> 0.4.2
monitor 0.15.0 -> 0.15.1
needs-you 0.6.0 -> 0.6.1
pages 0.3.0 -> 0.3.1
plan 0.6.0 -> 0.6.1
pm-check 0.3.0 -> 0.3.1
pod-check 0.1.7 -> 0.1.8
pod-login 0.3.1 -> 0.3.2
pod-pool 0.21.0 -> 0.21.1
progress 0.4.0 -> 0.4.1
quality 0.5.0 -> 0.5.1
release 0.2.1 -> 0.2.2
review 1.7.0 -> 1.7.1

## 5.3.15

suite v0.20270101.1 -> v0.20270101.2
ci-box 1.16.1 -> 1.16.2
cistore 0.12.0 -> 0.12.0
dev-pod 2.7.0 -> 2.7.0
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.5 -> 0.4.5
landing 1.12.1 -> 1.12.1
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.7 -> 0.5.7
map-check 1.10.1 -> 1.10.1
model-use 0.4.1 -> 0.4.1
monitor 0.15.0 -> 0.15.0
needs-you 0.6.0 -> 0.6.0
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.1
pod-pool 0.21.0 -> 0.21.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.7.0 -> 1.7.0

## 5.3.14

suite v0.20270101.0 -> v0.20270101.1
ci-box 1.16.0 -> 1.16.1
cistore 0.12.0 -> 0.12.0
dev-pod 2.7.0 -> 2.7.0
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.5 -> 0.4.5
landing 1.12.1 -> 1.12.1
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.7 -> 0.5.7
map-check 1.10.1 -> 1.10.1
model-use 0.4.1 -> 0.4.1
monitor 0.15.0 -> 0.15.0
needs-you 0.6.0 -> 0.6.0
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.21.0 -> 0.21.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.7.0 -> 1.7.0

## 5.3.13

suite v0.20261231.2 -> v0.20270101.0
ci-box 1.15.0 -> 1.16.0
cistore 0.11.2 -> 0.12.0
dev-pod 2.6.5 -> 2.7.0
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.4 -> 0.4.5
landing 1.12.0 -> 1.12.1
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.6 -> 0.5.7
map-check 1.10.1 -> 1.10.1
model-use 0.4.0 -> 0.4.1
monitor 0.14.0 -> 0.15.0
needs-you 0.5.6 -> 0.6.0
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.20.0 -> 0.21.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.6.4 -> 1.7.0

## 5.3.12

suite v0.20261231.1 -> v0.20261231.2
ci-box 1.14.0 -> 1.15.0
cistore 0.11.1 -> 0.11.2
dev-pod 2.6.4 -> 2.6.5
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.3 -> 0.4.4
landing 1.11.0 -> 1.12.0
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.5 -> 0.5.6
map-check 1.10.1 -> 1.10.1
model-use 0.4.0 -> 0.4.0
monitor 0.13.2 -> 0.14.0
needs-you 0.5.5 -> 0.5.6
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.19.0 -> 0.20.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.6.3 -> 1.6.4

## 5.3.11

suite v0.20261231.0 -> v0.20261231.1
ci-box 1.13.0 -> 1.14.0
cistore 0.11.1 -> 0.11.1
dev-pod 2.6.4 -> 2.6.4
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.3 -> 0.4.3
landing 1.10.1 -> 1.11.0
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.4 -> 0.5.5
map-check 1.10.1 -> 1.10.1
model-use 0.4.0 -> 0.4.0
monitor 0.13.1 -> 0.13.2
needs-you 0.5.5 -> 0.5.5
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.19.0 -> 0.19.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.6.2 -> 1.6.3

## 5.3.10

suite v0.20261230.1 -> v0.20261231.0
ci-box 1.12.0 -> 1.13.0
cistore 0.11.0 -> 0.11.1
dev-pod 2.6.3 -> 2.6.4
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.2 -> 0.4.3
landing 1.10.0 -> 1.10.1
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.3 -> 0.5.4
map-check 1.10.1 -> 1.10.1
model-use 0.4.0 -> 0.4.0
monitor 0.13.0 -> 0.13.1
needs-you 0.5.4 -> 0.5.5
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.19.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.6.1 -> 1.6.2

## 5.3.9

suite v0.20261230.0 -> v0.20261230.1
ci-box 1.11.0 -> 1.12.0
cistore 0.11.0 -> 0.11.0
dev-pod 2.6.3 -> 2.6.3
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.2 -> 0.4.2
landing 1.9.0 -> 1.10.0
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.2 -> 0.5.3
map-check 1.10.1 -> 1.10.1
model-use 0.4.0 -> 0.4.0
monitor 0.12.3 -> 0.13.0
needs-you 0.5.4 -> 0.5.4
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.6.0 -> 1.6.1

## 5.3.8

suite v0.20261229.4 -> v0.20261230.0
ci-box 1.10.0 -> 1.11.0
cistore 0.11.0 -> 0.11.0
dev-pod 2.6.2 -> 2.6.3
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.2 -> 0.4.2
landing 1.8.0 -> 1.9.0
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.1 -> 0.5.2
map-check 1.10.1 -> 1.10.1
model-use 0.4.0 -> 0.4.0
monitor 0.12.2 -> 0.12.3
needs-you 0.5.4 -> 0.5.4
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.5.1 -> 1.6.0

## 5.3.7

* The sample `factory.toml` has the `[plan]` table, without which `plan new`, `plan submit` and the Monitor refuse a project. A project that copied the sample before adds `[plan]` with `worktrees` and `base`.
* The joining guide names what a machine needs first, the four places a login is looked up, `[plan]`, the first `plan new` and the Monitor's `monitor.toml`. It says which Windows and Mac lines are not tried.

suite v0.20261229.3 -> v0.20261229.4
ci-box 1.10.0 -> 1.10.0
cistore 0.11.0 -> 0.11.0
dev-pod 2.6.2 -> 2.6.2
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.2 -> 0.4.2
landing 1.8.0 -> 1.8.0
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.1 -> 0.5.1
map-check 1.10.0 -> 1.10.1
model-use 0.4.0 -> 0.4.0
monitor 0.12.2 -> 0.12.2
needs-you 0.5.4 -> 0.5.4
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.5.1 -> 1.5.1

## 5.3.6

suite v0.20261229.2 -> v0.20261229.3
ci-box 1.10.0 -> 1.10.0
cistore 0.11.0 -> 0.11.0
dev-pod 2.6.1 -> 2.6.2
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.2 -> 0.4.2
landing 1.8.0 -> 1.8.0
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.1 -> 0.5.1
map-check 1.10.0 -> 1.10.0
model-use 0.4.0 -> 0.4.0
monitor 0.12.2 -> 0.12.2
needs-you 0.5.4 -> 0.5.4
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.5.1 -> 1.5.1

## 5.3.5

suite v0.20261229.1 -> v0.20261229.2
ci-box 1.9.0 -> 1.10.0
cistore 0.11.0 -> 0.11.0
dev-pod 2.6.1 -> 2.6.1
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.2 -> 0.4.2
landing 1.7.0 -> 1.8.0
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.0 -> 0.5.1
map-check 1.10.0 -> 1.10.0
model-use 0.4.0 -> 0.4.0
monitor 0.12.1 -> 0.12.2
needs-you 0.5.4 -> 0.5.4
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.5.0 -> 1.5.1

## 5.3.4

The refinement, orchestration and PM skills say that a program which must act as an identity's GitHub App is run with `plan as-app`, never with a client id, key file or token as a flag. The PM runs it for agent-one from its own place and keeps no App value in `notes.md`.

## 5.3.3

suite v0.20261229.0 -> v0.20261229.1
ci-box 1.8.0 -> 1.9.0
cistore 0.11.0 -> 0.11.0
dev-pod 2.6.0 -> 2.6.1
fomo 0.3.3 -> 0.3.3
fomo-agents 2.4.0 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.2 -> 0.1.2
job-runner 0.4.2 -> 0.4.2
landing 1.7.0 -> 1.7.0
linear 0.6.0 -> 0.6.0
map-caretaker 0.5.0 -> 0.5.0
map-check 1.10.0 -> 1.10.0
model-use 0.4.0 -> 0.4.0
monitor 0.12.0 -> 0.12.1
needs-you 0.5.4 -> 0.5.4
pages 0.3.0 -> 0.3.0
plan 0.6.0 -> 0.6.0
pm-check 0.3.0 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.4.0 -> 0.4.0
quality 0.5.0 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.5.0 -> 1.5.0

## 5.3.2

suite v0.20261228.6 -> v0.20261229.0
ci-box 1.7.3 -> 1.8.0
cistore 0.10.2 -> 0.11.0
dev-pod 2.5.2 -> 2.6.0
fomo 0.3.3 -> 0.3.3
fomo-agents 2.3.2 -> 2.4.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.1 -> 0.1.2
job-runner 0.4.2 -> 0.4.2
landing 1.6.5 -> 1.7.0
linear 0.5.4 -> 0.6.0
map-caretaker 0.4.6 -> 0.5.0
map-check 1.9.3 -> 1.10.0
model-use 0.4.0 -> 0.4.0
monitor 0.11.3 -> 0.12.0
needs-you 0.5.4 -> 0.5.4
pages 0.2.2 -> 0.3.0
plan 0.5.0 -> 0.6.0
pm-check 0.2.6 -> 0.3.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.3.4 -> 0.4.0
quality 0.4.4 -> 0.5.0
release 0.2.1 -> 0.2.1
review 1.4.5 -> 1.5.0

## 5.3.1

suite v0.20261228.5 -> v0.20261228.6
ci-box 1.7.2 -> 1.7.3
cistore 0.10.2 -> 0.10.2
dev-pod 2.5.1 -> 2.5.2
fomo 0.3.3 -> 0.3.3
fomo-agents 2.3.2 -> 2.3.2
go-starts 0.1.0 -> 0.1.0
hooks 0.1.1 -> 0.1.1
job-runner 0.4.2 -> 0.4.2
landing 1.6.4 -> 1.6.5
linear 0.5.4 -> 0.5.4
map-caretaker 0.4.5 -> 0.4.6
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.11.2 -> 0.11.3
needs-you 0.5.4 -> 0.5.4
pages 0.2.1 -> 0.2.2
plan 0.4.1 -> 0.5.0
pm-check 0.2.6 -> 0.2.6
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.3.4 -> 0.3.4
quality 0.4.4 -> 0.4.4
release 0.2.1 -> 0.2.1
review 1.4.4 -> 1.4.5

## 5.3.0

The step executor and orchestration read a workflow run's result with the suite's new `plan runs` instead of waiting for what a passing run would make (an image tag, a release). It works on a dev pod, which has no `gh`. The App needs the Actions: Read-only permission.

## 5.2.5

suite v0.20261228.4 -> v0.20261228.5
ci-box 1.7.1 -> 1.7.2
cistore 0.10.2 -> 0.10.2
dev-pod 2.5.1 -> 2.5.1
fomo 0.3.3 -> 0.3.3
fomo-agents 2.3.1 -> 2.3.2
go-starts 0.1.0 -> 0.1.0
hooks 0.1.1 -> 0.1.1
job-runner 0.4.2 -> 0.4.2
landing 1.6.3 -> 1.6.4
linear 0.5.4 -> 0.5.4
map-caretaker 0.4.4 -> 0.4.5
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.11.1 -> 0.11.2
needs-you 0.5.4 -> 0.5.4
pages 0.2.1 -> 0.2.1
plan 0.4.1 -> 0.4.1
pm-check 0.2.6 -> 0.2.6
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.3.4 -> 0.3.4
quality 0.4.4 -> 0.4.4
release 0.2.1 -> 0.2.1
review 1.4.3 -> 1.4.4

## 5.2.4

suite v0.20261228.3 -> v0.20261228.4
ci-box 1.7.0 -> 1.7.1
cistore 0.10.2 -> 0.10.2
dev-pod 2.5.1 -> 2.5.1
fomo 0.3.3 -> 0.3.3
fomo-agents 2.3.1 -> 2.3.1
go-starts 0.1.0 -> 0.1.0
hooks 0.1.1 -> 0.1.1
job-runner 0.4.2 -> 0.4.2
landing 1.6.2 -> 1.6.3
linear 0.5.3 -> 0.5.4
map-caretaker 0.4.3 -> 0.4.4
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.11.0 -> 0.11.1
needs-you 0.5.4 -> 0.5.4
pages 0.2.1 -> 0.2.1
plan 0.4.1 -> 0.4.1
pm-check 0.2.5 -> 0.2.6
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.3.4 -> 0.3.4
quality 0.4.3 -> 0.4.4
release 0.2.1 -> 0.2.1
review 1.4.2 -> 1.4.3

## 5.2.3

suite v0.20261228.2 -> v0.20261228.3
ci-box 1.6.1 -> 1.7.0
cistore 0.10.1 -> 0.10.2
dev-pod 2.5.0 -> 2.5.1
fomo 0.3.3 -> 0.3.3
fomo-agents 2.3.0 -> 2.3.1
go-starts 0.1.0 -> 0.1.0
hooks 0.1.1 -> 0.1.1
job-runner 0.4.2 -> 0.4.2
landing 1.6.1 -> 1.6.2
linear 0.5.2 -> 0.5.3
map-caretaker 0.4.2 -> 0.4.3
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.10.3 -> 0.11.0
needs-you 0.5.4 -> 0.5.4
pages 0.2.0 -> 0.2.1
plan 0.4.0 -> 0.4.1
pm-check 0.2.4 -> 0.2.5
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.3.3 -> 0.3.4
quality 0.4.2 -> 0.4.3
release 0.2.1 -> 0.2.1
review 1.4.1 -> 1.4.2

## 5.2.2

suite v0.20261228.1 -> v0.20261228.2
ci-box 1.6.1 -> 1.6.1
cistore 0.10.1 -> 0.10.1
dev-pod 2.5.0 -> 2.5.0
fomo 0.3.3 -> 0.3.3
fomo-agents 2.3.0 -> 2.3.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.1 -> 0.1.1
job-runner 0.4.2 -> 0.4.2
landing 1.6.1 -> 1.6.1
linear 0.5.2 -> 0.5.2
map-caretaker 0.4.2 -> 0.4.2
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.10.2 -> 0.10.3
needs-you 0.5.4 -> 0.5.4
pages 0.2.0 -> 0.2.0
plan 0.4.0 -> 0.4.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.4.1 -> 1.4.1

## 5.2.1

suite v0.20261228.0 -> v0.20261228.1
ci-box 1.6.1 -> 1.6.1
cistore 0.10.1 -> 0.10.1
dev-pod 2.5.0 -> 2.5.0
fomo 0.3.2 -> 0.3.3
fomo-agents 2.3.0 -> 2.3.0
go-starts 0.1.0 -> 0.1.0
hooks 0.1.0 -> 0.1.1
job-runner 0.4.2 -> 0.4.2
landing 1.6.1 -> 1.6.1
linear 0.5.2 -> 0.5.2
map-caretaker 0.4.2 -> 0.4.2
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.10.2 -> 0.10.2
needs-you 0.5.4 -> 0.5.4
pages 0.2.0 -> 0.2.0
plan 0.4.0 -> 0.4.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.4.1 -> 1.4.1

## 5.2.0

* `skills/efiongs-fomo-map/scripts/tools.py`, the Python form of the launcher, is gone. Run a tool with `.fomo-bin/fomo <tool> ...`, which `fomo-agents install` places; a checkout that has no launcher runs the published first-download script (`docs/joining.md`, "Get the launcher"). A project's own script or hook that still calls `tools.py` has to move to the launcher before it installs this release. `tools-manifest.json` stays where it was.
* The joining guide's one-line first download is replaced by that script, saved to a file and then run.
* The joining guide and the sample `factory.toml` say how a project turns on the Factory's git hooks: a `[hooks]` table, then `.fomo-bin/fomo hooks on`.

## 5.1.10

suite v0.20261227.3 -> v0.20261228.0
ci-box 1.6.0 -> 1.6.1
cistore 0.10.1 -> 0.10.1
dev-pod 2.4.0 -> 2.5.0
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.1 -> 2.3.0
go-starts 0.1.0 -> 0.1.0
hooks (new) -> 0.1.0
job-runner 0.4.2 -> 0.4.2
landing 1.6.0 -> 1.6.1
linear 0.5.2 -> 0.5.2
map-caretaker 0.4.1 -> 0.4.2
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.10.1 -> 0.10.2
needs-you 0.5.4 -> 0.5.4
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.4.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.18.0 -> 0.18.0
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.4.0 -> 1.4.1

## 5.1.9

suite v0.20261227.2 -> v0.20261227.3
ci-box 1.5.0 -> 1.6.0
cistore 0.10.0 -> 0.10.1
dev-pod 2.3.5 -> 2.4.0
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.1 -> 2.2.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.4.1 -> 0.4.2
landing 1.5.0 -> 1.6.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.4.0 -> 0.4.1
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.10.0 -> 0.10.1
needs-you 0.5.3 -> 0.5.4
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.17.1 -> 0.18.0
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.3.0 -> 1.4.0

## 5.1.8

suite v0.20261227.1 -> v0.20261227.2
ci-box 1.4.1 -> 1.5.0
cistore 0.10.0 -> 0.10.0
dev-pod 2.3.5 -> 2.3.5
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.1 -> 2.2.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.4.1 -> 0.4.1
landing 1.4.2 -> 1.5.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.3.0 -> 0.4.0
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.9.2 -> 0.10.0
needs-you 0.5.3 -> 0.5.3
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.17.1 -> 0.17.1
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.2.2 -> 1.3.0

## 5.1.7

suite v0.20261227.0 -> v0.20261227.1
ci-box 1.4.0 -> 1.4.1
cistore 0.10.0 -> 0.10.0
dev-pod 2.3.5 -> 2.3.5
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.1 -> 2.2.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.4.1 -> 0.4.1
landing 1.4.1 -> 1.4.2
linear 0.5.2 -> 0.5.2
map-caretaker 0.3.0 -> 0.3.0
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.9.1 -> 0.9.2
needs-you 0.5.3 -> 0.5.3
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.17.1 -> 0.17.1
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.2.2 -> 1.2.2

## 5.1.6

suite v0.20261226.8 -> v0.20261227.0
ci-box 1.4.0 -> 1.4.0
cistore 0.10.0 -> 0.10.0
dev-pod 2.3.5 -> 2.3.5
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.1 -> 2.2.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.4.1 -> 0.4.1
landing 1.4.1 -> 1.4.1
linear 0.5.2 -> 0.5.2
map-caretaker 0.3.0 -> 0.3.0
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.9.0 -> 0.9.1
needs-you 0.5.3 -> 0.5.3
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.17.0 -> 0.17.1
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.2.2 -> 1.2.2

## 5.1.5

suite v0.20261226.7 -> v0.20261226.8
ci-box 1.4.0 -> 1.4.0
cistore 0.10.0 -> 0.10.0
dev-pod 2.3.4 -> 2.3.5
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.1 -> 2.2.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.4.1 -> 0.4.1
landing 1.4.1 -> 1.4.1
linear 0.5.2 -> 0.5.2
map-caretaker 0.3.0 -> 0.3.0
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.9.0 -> 0.9.0
needs-you 0.5.3 -> 0.5.3
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.17.0 -> 0.17.0
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.2.1 -> 1.2.2

## 5.1.4

suite v0.20261226.6 -> v0.20261226.7
ci-box 1.3.0 -> 1.4.0
cistore 0.9.0 -> 0.10.0
dev-pod 2.3.3 -> 2.3.4
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.1 -> 2.2.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.4.0 -> 0.4.1
landing 1.4.0 -> 1.4.1
linear 0.5.2 -> 0.5.2
map-caretaker 0.3.0 -> 0.3.0
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.8.0 -> 0.9.0
needs-you 0.5.2 -> 0.5.3
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.16.0 -> 0.17.0
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.2.0 -> 1.2.1

## 5.1.3

suite v0.20261226.5 -> v0.20261226.6
ci-box 1.2.2 -> 1.3.0
cistore 0.8.3 -> 0.9.0
dev-pod 2.3.2 -> 2.3.3
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.1 -> 2.2.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.4.0
landing 1.3.0 -> 1.4.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.3 -> 0.3.0
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.7.0 -> 0.8.0
needs-you 0.5.1 -> 0.5.2
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.16.0
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.3 -> 1.2.0

## 5.1.2

suite v0.20261226.4 -> v0.20261226.5
ci-box 1.2.1 -> 1.2.2
cistore 0.8.3 -> 0.8.3
dev-pod 2.3.2 -> 2.3.2
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.1 -> 2.2.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.3.2
landing 1.2.1 -> 1.3.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.2 -> 0.2.3
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.6.1 -> 0.7.0
needs-you 0.5.1 -> 0.5.1
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.15.1
progress 0.3.3 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.2 -> 1.1.3
soak-check 0.1.7 -> (removed)

## 5.1.1

suite v0.20261226.3 -> v0.20261226.4
ci-box 1.2.0 -> 1.2.1
cistore 0.8.3 -> 0.8.3
dev-pod 2.3.1 -> 2.3.2
fomo 0.3.2 -> 0.3.2
fomo-agents 2.2.0 -> 2.2.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.3.2
landing 1.2.0 -> 1.2.1
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.1 -> 0.2.2
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.6.0 -> 0.6.1
needs-you 0.5.1 -> 0.5.1
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.4 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.15.1
progress 0.3.2 -> 0.3.3
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.1 -> 1.1.2
soak-check 0.1.7 -> 0.1.7

## 5.1.0

The manager's skill (`efiongs-fomo-pm`) starts from its own place, `~/.config/efiongs-fomo/pm/`, with `fomo-agents fm claude`. Its Linear writes and check now run there, as agent-one and on the place's launcher (the Factory's range), not a product's pin. It may run a product's command itself, from that product's checkout with its launcher, in one call that leaves its own folder where it was (a subshell), so the command is agent-eva; it sets `FOMO_IDENTITY` only on a single command that needs agent-one. Every session it opens is in a product's checkout. It reads each product checkout's `AGENTS.md` / `CLAUDE.md`.

## 5.0.15

suite v0.20261226.2 -> v0.20261226.3
ci-box 1.2.0 -> 1.2.0
cistore 0.8.3 -> 0.8.3
dev-pod 2.3.1 -> 2.3.1
fomo 0.3.2 -> 0.3.2
fomo-agents 2.1.0 -> 2.2.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.3.2
landing 1.2.0 -> 1.2.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.1 -> 0.2.1
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.6.0 -> 0.6.0
needs-you 0.5.1 -> 0.5.1
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.3 -> 0.2.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.15.1
progress 0.3.2 -> 0.3.2
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.1 -> 1.1.1
soak-check 0.1.7 -> 0.1.7

## 5.0.14

suite v0.20261226.1 -> v0.20261226.2
ci-box 1.2.0 -> 1.2.0
cistore 0.8.3 -> 0.8.3
dev-pod 2.3.0 -> 2.3.1
fomo 0.3.2 -> 0.3.2
fomo-agents 2.1.0 -> 2.1.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.3.2
landing 1.2.0 -> 1.2.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.1 -> 0.2.1
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.6.0 -> 0.6.0
needs-you 0.5.1 -> 0.5.1
pages 0.2.0 -> 0.2.0
plan 0.3.0 -> 0.3.0
pm-check 0.2.3 -> 0.2.3
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.15.1
progress 0.3.2 -> 0.3.2
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.1 -> 1.1.1
soak-check 0.1.7 -> 0.1.7

## 5.0.13

suite v0.20261226.0 -> v0.20261226.1
ci-box 1.2.0 -> 1.2.0
cistore 0.8.3 -> 0.8.3
dev-pod 2.3.0 -> 2.3.0
fomo 0.3.2 -> 0.3.2
fomo-agents 2.1.0 -> 2.1.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.3.2
landing 1.2.0 -> 1.2.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.1 -> 0.2.1
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.6.0 -> 0.6.0
needs-you 0.5.1 -> 0.5.1
pages 0.2.0 -> 0.2.0
plan 0.2.2 -> 0.3.0
pm-check 0.2.3 -> 0.2.3
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.15.1
progress 0.3.2 -> 0.3.2
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.1 -> 1.1.1
soak-check 0.1.7 -> 0.1.7

## 5.0.12

efiongs-fomo-linear conventions, step executor, step remediator and map steward: never write in a project's main checkout; write by absolute path, because a .NET file call resolves a relative path against the folder the shell started in; and what to do when `plan new` or `plan submit` warns about it.

## 5.0.11

efiongs-fomo-pages: the settings line says a team-only pages file works: `PAGES_REPOSITORY` and `PAGES_BASE` come from the Factory's `settings.env`, the client signs in through its own helper (needs `FOMO_IDENTITY`), and it runs from a plan's worktree too.

## 5.0.10

suite v0.20261225.4 -> v0.20261226.0
ci-box 1.2.0 -> 1.2.0
cistore 0.8.3 -> 0.8.3
dev-pod 2.3.0 -> 2.3.0
fomo 0.3.2 -> 0.3.2
fomo-agents 2.1.0 -> 2.1.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.3.2
landing 1.2.0 -> 1.2.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.1 -> 0.2.1
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.5.2 -> 0.6.0
needs-you 0.5.1 -> 0.5.1
pages 0.2.0 -> 0.2.0
plan 0.2.2 -> 0.2.2
pm-check 0.2.3 -> 0.2.3
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.15.1
progress 0.3.2 -> 0.3.2
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.1 -> 1.1.1
soak-check 0.1.7 -> 0.1.7

## 5.0.9

suite v0.20261225.3 -> v0.20261225.4
ci-box 1.1.2 -> 1.2.0
cistore 0.8.3 -> 0.8.3
dev-pod 2.3.0 -> 2.3.0
fomo 0.3.2 -> 0.3.2
fomo-agents 2.1.0 -> 2.1.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.3.2
landing 1.2.0 -> 1.2.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.1 -> 0.2.1
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.5.1 -> 0.5.2
needs-you 0.5.1 -> 0.5.1
pages 0.1.2 -> 0.2.0
plan 0.2.2 -> 0.2.2
pm-check 0.2.3 -> 0.2.3
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.15.1
progress 0.3.2 -> 0.3.2
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.1 -> 1.1.1
soak-check 0.1.7 -> 0.1.7

## 5.0.8

suite v0.20261225.2 -> v0.20261225.3
ci-box 1.1.1 -> 1.1.2
cistore 0.8.3 -> 0.8.3
dev-pod 2.3.0 -> 2.3.0
fomo 0.3.2 -> 0.3.2
fomo-agents 2.1.0 -> 2.1.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.3.2
landing 1.1.0 -> 1.2.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.0 -> 0.2.1
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.5.0 -> 0.5.1
needs-you 0.5.1 -> 0.5.1
pages 0.1.2 -> 0.1.2
plan 0.2.2 -> 0.2.2
pm-check 0.2.3 -> 0.2.3
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.15.1
progress 0.3.2 -> 0.3.2
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.0 -> 1.1.1
soak-check 0.1.7 -> 0.1.7

## 5.0.7

suite v0.20261225.1 -> v0.20261225.2
ci-box 1.1.0 -> 1.1.1
cistore 0.8.3 -> 0.8.3
dev-pod 2.3.0 -> 2.3.0
fomo 0.3.2 -> 0.3.2
fomo-agents 2.1.0 -> 2.1.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.2 -> 0.3.2
landing 1.1.0 -> 1.1.0
linear 0.5.2 -> 0.5.2
map-caretaker 0.2.0 -> 0.2.0
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.5.0 -> 0.5.0
needs-you 0.5.1 -> 0.5.1
pages 0.1.2 -> 0.1.2
plan 0.2.2 -> 0.2.2
pm-check 0.2.3 -> 0.2.3
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.1 -> 0.15.1
progress 0.3.2 -> 0.3.2
quality 0.4.2 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.1.0 -> 1.1.0
soak-check 0.1.7 -> 0.1.7

## 5.0.6

suite v0.20261225.0 -> v0.20261225.1
ci-box 1.0.3 -> 1.1.0
cistore 0.8.2 -> 0.8.3
dev-pod 2.2.0 -> 2.3.0
fomo 0.3.1 -> 0.3.2
fomo-agents 2.0.0 -> 2.1.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.1 -> 0.3.2
landing 1.0.2 -> 1.1.0
linear 0.5.1 -> 0.5.2
map-caretaker 0.1.2 -> 0.2.0
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.4.0 -> 0.5.0
needs-you 0.5.0 -> 0.5.1
pages 0.1.2 -> 0.1.2
plan 0.2.1 -> 0.2.2
pm-check 0.2.2 -> 0.2.3
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.0 -> 0.15.1
progress 0.3.1 -> 0.3.2
quality 0.4.1 -> 0.4.2
release 0.2.1 -> 0.2.1
review 1.0.1 -> 1.1.0
soak-check 0.1.7 -> 0.1.7

## 5.0.5

suite v0.20261224.4 -> v0.20261225.0
ci-box 1.0.3 -> 1.0.3
cistore 0.8.2 -> 0.8.2
dev-pod 2.1.0 -> 2.2.0
fomo 0.3.1 -> 0.3.1
fomo-agents 2.0.0 -> 2.0.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.1 -> 0.3.1
landing 1.0.2 -> 1.0.2
linear 0.5.1 -> 0.5.1
map-caretaker 0.1.2 -> 0.1.2
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.4.0 -> 0.4.0
needs-you 0.5.0 -> 0.5.0
pages 0.1.2 -> 0.1.2
plan 0.2.1 -> 0.2.1
pm-check 0.2.2 -> 0.2.2
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.0 -> 0.15.0
progress 0.3.1 -> 0.3.1
quality 0.4.1 -> 0.4.1
release 0.2.1 -> 0.2.1
review 1.0.1 -> 1.0.1
soak-check 0.1.7 -> 0.1.7

## 5.0.4

suite v0.20261224.3 -> v0.20261224.4
ci-box 1.0.2 -> 1.0.3
cistore 0.8.2 -> 0.8.2
dev-pod 2.0.2 -> 2.1.0
fomo 0.3.1 -> 0.3.1
fomo-agents 2.0.0 -> 2.0.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.1 -> 0.3.1
landing 1.0.2 -> 1.0.2
linear 0.5.1 -> 0.5.1
map-caretaker 0.1.2 -> 0.1.2
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.4.0 -> 0.4.0
needs-you 0.5.0 -> 0.5.0
pages 0.1.2 -> 0.1.2
plan 0.2.1 -> 0.2.1
pm-check 0.2.2 -> 0.2.2
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.0 -> 0.15.0
progress 0.3.1 -> 0.3.1
quality 0.4.1 -> 0.4.1
release 0.2.1 -> 0.2.1
review 1.0.1 -> 1.0.1
soak-check 0.1.7 -> 0.1.7

## 5.0.3

suite v0.20261224.2 -> v0.20261224.3
ci-box 1.0.2 -> 1.0.2
cistore 0.8.2 -> 0.8.2
dev-pod 2.0.1 -> 2.0.2
fomo 0.3.1 -> 0.3.1
fomo-agents 2.0.0 -> 2.0.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.1 -> 0.3.1
landing 1.0.2 -> 1.0.2
linear 0.5.1 -> 0.5.1
map-caretaker 0.1.2 -> 0.1.2
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.4.0 -> 0.4.0
needs-you 0.5.0 -> 0.5.0
pages 0.1.2 -> 0.1.2
plan 0.2.1 -> 0.2.1
pm-check 0.2.2 -> 0.2.2
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.0 -> 0.15.0
progress 0.3.1 -> 0.3.1
quality 0.4.1 -> 0.4.1
release 0.2.1 -> 0.2.1
review 1.0.1 -> 1.0.1
soak-check 0.1.7 -> 0.1.7

## 5.0.2

suite v0.20261224.1 -> v0.20261224.2
ci-box 1.0.2 -> 1.0.2
cistore 0.8.2 -> 0.8.2
dev-pod 2.0.1 -> 2.0.1
fomo 0.3.1 -> 0.3.1
fomo-agents 2.0.0 -> 2.0.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.1 -> 0.3.1
landing 1.0.2 -> 1.0.2
linear 0.5.1 -> 0.5.1
map-caretaker 0.1.2 -> 0.1.2
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.4.0 -> 0.4.0
needs-you 0.5.0 -> 0.5.0
pages 0.1.2 -> 0.1.2
plan 0.2.1 -> 0.2.1
pm-check 0.2.1 -> 0.2.2
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.0 -> 0.15.0
progress 0.3.1 -> 0.3.1
quality 0.4.1 -> 0.4.1
release 0.2.1 -> 0.2.1
review 1.0.1 -> 1.0.1
soak-check 0.1.7 -> 0.1.7

## 5.0.1

The fallback launcher `tools.py` keeps released binaries where `fomo` does since FOMO-314: `suites` in the Factory's cache folder (`%LOCALAPPDATA%\efiongs-fomo\cache\suites` on Windows, `~/Library/Caches/efiongs-fomo/suites` on a Mac, `efiongs-fomo/suites` in `$XDG_CACHE_HOME` or `~/.cache` elsewhere). `AFT_CACHE` still wins. Binaries in the old folder are downloaded again once; the old folder can be deleted. The map skill's launcher paragraph and the Linear skill's token-cache sentence name the new folders.

## 5.0.0

The package drops PI as a harness. `package.json` lists the skills and agents under the `fomo` key (`{"skills": [...], "agents": [...]}`) in place of `pi`; it needs a `fomo-agents` that reads `fomo` (suite v0.20261224.0 or later). The PI deny-paths extension (`skills/efiongs-fomo-linear/pi-extension/`) is gone and no agent carries `inheritSkills`. A project that tracked `.pi/settings.json` for the package can delete it.

## 4.0.1

suite v0.20261224.0 -> v0.20261224.1
ci-box 1.0.1 -> 1.0.2
cistore 0.8.1 -> 0.8.2
dev-pod 2.0.0 -> 2.0.1
fomo 0.3.1 -> 0.3.1
fomo-agents 2.0.0 -> 2.0.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.1 -> 0.3.1
landing 1.0.1 -> 1.0.2
linear 0.5.0 -> 0.5.1
map-caretaker 0.1.1 -> 0.1.2
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.3.2 -> 0.4.0
needs-you 0.5.0 -> 0.5.0
pages 0.1.2 -> 0.1.2
plan 0.2.0 -> 0.2.1
pm-check 0.2.0 -> 0.2.1
pod-check 0.1.7 -> 0.1.7
pod-login 0.3.0 -> 0.3.0
pod-pool 0.15.0 -> 0.15.0
progress 0.3.0 -> 0.3.1
quality 0.4.0 -> 0.4.1
release 0.2.1 -> 0.2.1
review 1.0.0 -> 1.0.1
soak-check 0.1.7 -> 0.1.7

## 4.0.0

suite v0.20261223.3 -> v0.20261224.0
ci-box 1.0.0 -> 1.0.1
cistore 0.8.0 -> 0.8.1
dev-pod 1.5.0 -> 2.0.0  MAJOR
fomo 0.3.1 -> 0.3.1
fomo-agents 1.7.1 -> 2.0.0  MAJOR
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.1 -> 0.3.1
landing 1.0.0 -> 1.0.1
linear 0.5.0 -> 0.5.0
map-caretaker 0.1.0 -> 0.1.1
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.3.1 -> 0.3.2
needs-you 0.4.0 -> 0.5.0
pages 0.1.2 -> 0.1.2
plan 0.2.0 -> 0.2.0
pm-check 0.2.0 -> 0.2.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.2.2 -> 0.3.0
pod-pool 0.15.0 -> 0.15.0
progress 0.2.0 -> 0.3.0
quality 0.4.0 -> 0.4.0
release 0.2.1 -> 0.2.1
review 0.16.1 -> 1.0.0  MAJOR
soak-check 0.1.7 -> 0.1.7

## 3.1.0

The skills now state rules that a project's own instructions carried before; a project can drop its copy.

* Shipping: remove the plan's worktree and branch as soon as the plan lands, without waiting for a release or deploy; check the branch is merged and the tree clean first; `branch -d` and `worktree remove`, never `--force` or `-D`; on a dev pod the session ends at submit. A submitted plan stays In Review until it lands or the owner drops it.
* Shipping: a red that merging the default branch clears is the branch's to fix; a known-flaky list never replaces fixing a cause; read the review before declaring a plan done; take the landing commit from first-parent history.
* Orchestration: push the branch when a step is complete, before setting it Done; a new suggestion becomes an issue, not a wider executor scope; resuming from a fetched branch or after a failed landing; a pod that lacks what a step needs pushes, stops and reports; run submit and the tests from the plan's own worktree.
* Refinement: search by the subject's own words; a plan that adds a paid GitHub job names it and why it is worth its cost; steps end in a runnable result where practical.
* Conventions: the app login cannot create labels; a `Relates to` trailer; run a background watch's command once in the foreground first; a fetched branch is not verified; Linear rules stay in the skills.
* Writing: never invent data; sizes are evidence only; no check enforces the shapes; a return is cut until the next cut loses something its reader uses.
* Quality, map, PM and quick fix: a compile alone is no verification; a frontend change is checked by screenshot; change-file folders stay out of a card's `paths`; a card can lose a backslash when written through a heredoc; the owner's word to start a quick fix needs no second question.
* Docs: `rg` and `fd` are machine tools; the project keeps a pointer to `AGENTS.md` in its worktrees folder; a short recipe for trialling a skill headless.

## 3.0.3

suite v0.20261223.2 -> v0.20261223.3
ci-box 1.0.0 -> 1.0.0
cistore 0.8.0 -> 0.8.0
dev-pod 1.5.0 -> 1.5.0
fomo 0.3.1 -> 0.3.1
fomo-agents 1.7.1 -> 1.7.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.1 -> 0.3.1
landing 1.0.0 -> 1.0.0
linear 0.5.0 -> 0.5.0
map-caretaker 0.1.0 -> 0.1.0
map-check 1.9.3 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.3.0 -> 0.3.1
needs-you 0.4.0 -> 0.4.0
pages 0.1.2 -> 0.1.2
plan 0.2.0 -> 0.2.0
pm-check 0.2.0 -> 0.2.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.2.2 -> 0.2.2
pod-pool 0.15.0 -> 0.15.0
progress 0.2.0 -> 0.2.0
quality 0.4.0 -> 0.4.0
release 0.2.1 -> 0.2.1
review 0.16.1 -> 0.16.1
soak-check 0.1.7 -> 0.1.7

## 3.0.2

The plan report and the PR report templates carry the FOMO logo, 48 px, left of the title block in their header (inline, decorative). Reports made from them show it once this package is installed.

## 3.0.1

The map skill, its card format, the caretaker prompt and the map steward say "map caretaker" where they said "map audit", after the rename in the suite. `Card-reviewed:` keeps its name. Prose only.

## 3.0.0

suite v0.20261223.1 -> v0.20261223.2
ci-box 0.5.1 -> 1.0.0  MAJOR
cistore 0.8.0 -> 0.8.0
dev-pod 1.5.0 -> 1.5.0
fomo 0.3.0 -> 0.3.1
fomo-agents 1.7.0 -> 1.7.1
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.0 -> 0.3.1
landing 0.7.1 -> 1.0.0  MAJOR
linear 0.5.0 -> 0.5.0
map-audit 0.2.1 -> (removed)
map-caretaker (new) -> 0.1.0
map-check 1.9.2 -> 1.9.3
model-use 0.4.0 -> 0.4.0
monitor 0.2.1 -> 0.3.0
needs-you 0.4.0 -> 0.4.0
pages 0.1.2 -> 0.1.2
plan 0.2.0 -> 0.2.0
pm-check 0.2.0 -> 0.2.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.2.2 -> 0.2.2
pod-pool 0.15.0 -> 0.15.0
progress 0.2.0 -> 0.2.0
quality 0.4.0 -> 0.4.0
release 0.2.1 -> 0.2.1
review 0.16.0 -> 0.16.1
soak-check 0.1.7 -> 0.1.7

## 2.4.8

suite v0.20261223.0 -> v0.20261223.1
ci-box 0.5.0 -> 0.5.1
cistore 0.8.0 -> 0.8.0
dev-pod 1.5.0 -> 1.5.0
fomo 0.3.0 -> 0.3.0
fomo-agents 1.7.0 -> 1.7.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.3.0 -> 0.3.0
landing 0.7.0 -> 0.7.1
linear 0.5.0 -> 0.5.0
map-audit 0.2.0 -> 0.2.1
map-check 1.9.2 -> 1.9.2
model-use 0.3.2 -> 0.4.0
monitor 0.2.0 -> 0.2.1
needs-you 0.4.0 -> 0.4.0
pages 0.1.2 -> 0.1.2
plan 0.2.0 -> 0.2.0
pm-check 0.2.0 -> 0.2.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.2.2 -> 0.2.2
pod-pool 0.15.0 -> 0.15.0
progress 0.2.0 -> 0.2.0
quality 0.4.0 -> 0.4.0
release 0.2.1 -> 0.2.1
review 0.15.0 -> 0.16.0
soak-check 0.1.7 -> 0.1.7

## 2.4.7

suite v0.20261222.4 -> v0.20261223.0
ci-box 0.4.4 -> 0.5.0
cistore 0.7.7 -> 0.8.0
dev-pod 1.4.4 -> 1.5.0
fomo 0.2.3 -> 0.3.0
fomo-agents 1.6.2 -> 1.7.0
go-starts 0.1.0 -> 0.1.0
job-runner 0.2.2 -> 0.3.0
landing 0.6.0 -> 0.7.0
linear 0.4.0 -> 0.5.0
map-audit 0.1.4 -> 0.2.0
map-check 1.9.2 -> 1.9.2
model-use 0.3.2 -> 0.3.2
monitor 0.1.3 -> 0.2.0
needs-you 0.3.18 -> 0.4.0
pages 0.1.2 -> 0.1.2
plan 0.1.11 -> 0.2.0
pm-check 0.1.4 -> 0.2.0
pod-check 0.1.7 -> 0.1.7
pod-login 0.2.2 -> 0.2.2
pod-pool 0.14.3 -> 0.15.0
progress 0.1.0 -> 0.2.0
quality 0.3.0 -> 0.4.0
release 0.2.1 -> 0.2.1
review 0.14.0 -> 0.15.0
soak-check 0.1.7 -> 0.1.7

## 2.4.6

suite v0.20261222.3 -> v0.20261222.4
ci-box 0.4.3 -> 0.4.4
cistore 0.7.6 -> 0.7.7
dev-pod 1.4.4 -> 1.4.4
fomo 0.2.3 -> 0.2.3
fomo-agents 1.6.2 -> 1.6.2
go-starts 0.1.0 -> 0.1.0
job-runner 0.2.2 -> 0.2.2
landing 0.5.3 -> 0.6.0
linear 0.3.2 -> 0.4.0
map-audit 0.1.3 -> 0.1.4
map-check 1.9.2 -> 1.9.2
model-use 0.3.2 -> 0.3.2
monitor 0.1.2 -> 0.1.3
needs-you 0.3.18 -> 0.3.18
pages 0.1.2 -> 0.1.2
plan 0.1.11 -> 0.1.11
pm-check 0.1.3 -> 0.1.4
pod-check 0.1.7 -> 0.1.7
pod-login 0.2.2 -> 0.2.2
pod-pool 0.14.3 -> 0.14.3
progress (new) -> 0.1.0
quality 0.2.2 -> 0.3.0
release 0.2.1 -> 0.2.1
review 0.13.3 -> 0.14.0
soak-check 0.1.7 -> 0.1.7

## 2.4.5

suite v0.20261222.2 -> v0.20261222.3
ci-box 0.4.3 -> 0.4.3
cistore 0.7.6 -> 0.7.6
dev-pod 1.4.4 -> 1.4.4
fomo 0.2.2 -> 0.2.3
fomo-agents 1.6.2 -> 1.6.2
go-starts 0.1.0 -> 0.1.0
job-runner 0.2.2 -> 0.2.2
landing 0.5.3 -> 0.5.3
linear 0.3.2 -> 0.3.2
map-audit 0.1.3 -> 0.1.3
map-check 1.9.2 -> 1.9.2
model-use 0.3.2 -> 0.3.2
monitor 0.1.2 -> 0.1.2
needs-you 0.3.18 -> 0.3.18
pages 0.1.2 -> 0.1.2
plan 0.1.11 -> 0.1.11
pm-check 0.1.3 -> 0.1.3
pod-check 0.1.7 -> 0.1.7
pod-login 0.2.2 -> 0.2.2
pod-pool 0.14.3 -> 0.14.3
quality 0.2.2 -> 0.2.2
release 0.2.1 -> 0.2.1
review 0.13.3 -> 0.13.3
soak-check 0.1.7 -> 0.1.7

## 2.4.4

suite v0.20261222.1 -> v0.20261222.2
ci-box 0.4.2 -> 0.4.3
cistore 0.7.5 -> 0.7.6
dev-pod 1.4.3 -> 1.4.4
fomo 0.2.1 -> 0.2.2
fomo-agents 1.6.1 -> 1.6.2
go-starts (new) -> 0.1.0
job-runner 0.2.1 -> 0.2.2
landing 0.5.2 -> 0.5.3
linear 0.3.1 -> 0.3.2
map-audit 0.1.2 -> 0.1.3
map-check 1.9.1 -> 1.9.2
model-use 0.3.1 -> 0.3.2
monitor 0.1.1 -> 0.1.2
needs-you 0.3.17 -> 0.3.18
pages 0.1.1 -> 0.1.2
plan 0.1.10 -> 0.1.11
pm-check 0.1.2 -> 0.1.3
pod-check 0.1.6 -> 0.1.7
pod-login 0.2.1 -> 0.2.2
pod-pool 0.14.2 -> 0.14.3
quality 0.2.1 -> 0.2.2
release 0.2.0 -> 0.2.1
review 0.13.2 -> 0.13.3
soak-check 0.1.6 -> 0.1.7

## 2.4.3

suite v0.20261222.0 -> v0.20261222.1
ci-box 0.4.1 -> 0.4.2
cistore 0.7.5 -> 0.7.5
dev-pod 1.4.3 -> 1.4.3
fomo 0.2.1 -> 0.2.1
fomo-agents 1.6.1 -> 1.6.1
job-runner 0.2.1 -> 0.2.1
landing 0.5.1 -> 0.5.2
linear 0.3.1 -> 0.3.1
map-audit 0.1.1 -> 0.1.2
map-check 1.9.1 -> 1.9.1
model-use 0.3.1 -> 0.3.1
monitor 0.1.0 -> 0.1.1
needs-you 0.3.17 -> 0.3.17
pages 0.1.1 -> 0.1.1
plan 0.1.10 -> 0.1.10
pm-check 0.1.2 -> 0.1.2
pod-check 0.1.6 -> 0.1.6
pod-login 0.2.1 -> 0.2.1
pod-pool 0.14.2 -> 0.14.2
quality 0.2.1 -> 0.2.1
release 0.2.0 -> 0.2.0
review 0.13.1 -> 0.13.2
soak-check 0.1.6 -> 0.1.6

## 2.4.2

suite v0.20261221.4 -> v0.20261222.0
ci-box 0.4.0 -> 0.4.1
cistore 0.7.4 -> 0.7.5
dev-pod 1.4.2 -> 1.4.3
fomo 0.2.0 -> 0.2.1
fomo-agents 1.6.0 -> 1.6.1
job-runner 0.2.0 -> 0.2.1
landing 0.5.0 -> 0.5.1
linear 0.3.0 -> 0.3.1
map-audit 0.1.0 -> 0.1.1
map-check 1.9.0 -> 1.9.1
model-use 0.3.0 -> 0.3.1
monitor (new) -> 0.1.0
needs-you 0.3.16 -> 0.3.17
pages 0.1.0 -> 0.1.1
plan 0.1.9 -> 0.1.10
pm-check 0.1.1 -> 0.1.2
pod-check 0.1.5 -> 0.1.6
pod-login 0.2.0 -> 0.2.1
pod-pool 0.14.1 -> 0.14.2
quality 0.2.0 -> 0.2.1
release 0.1.0 -> 0.2.0
review 0.13.0 -> 0.13.1
soak-check 0.1.5 -> 0.1.6

## 2.4.1

suite v0.20261221.3 -> v0.20261221.4
ci-box 0.3.3 -> 0.4.0
cistore 0.7.4 -> 0.7.4
dev-pod 1.4.1 -> 1.4.2
fomo 0.2.0 -> 0.2.0
fomo-agents 1.6.0 -> 1.6.0
job-runner 0.1.21 -> 0.2.0
landing 0.4.5 -> 0.5.0
linear 0.3.0 -> 0.3.0
map-audit (new) -> 0.1.0
map-check 1.8.1 -> 1.9.0
model-use 0.3.0 -> 0.3.0
needs-you 0.3.15 -> 0.3.16
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.9
pm-check 0.1.1 -> 0.1.1
pod-check 0.1.5 -> 0.1.5
pod-login 0.2.0 -> 0.2.0
pod-pool 0.14.0 -> 0.14.1
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.12.0 -> 0.13.0
soak-check 0.1.5 -> 0.1.5

## 2.4.0

The invariant-audit prompt now says how each decision block is written so `map-check` can verify it (the four questions are unchanged). The map-audit prompt says a later pass judges the invariant lists. Card format: a project's scheduled audit may change or drop an invariant once `map-check` has verified the decision; a plan's pull request still shows its invariants to the owner. A split adds one row to the index and changes no other line of it.

## 2.3.7

suite v0.20261221.2 -> v0.20261221.3
ci-box 0.3.2 -> 0.3.3
cistore 0.7.3 -> 0.7.4
dev-pod 1.4.0 -> 1.4.1
fomo 0.2.0 -> 0.2.0
fomo-agents 1.6.0 -> 1.6.0
job-runner 0.1.20 -> 0.1.21
landing 0.4.4 -> 0.4.5
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.2.1 -> 0.3.0
needs-you 0.3.14 -> 0.3.15
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pm-check 0.1.1 -> 0.1.1
pod-check 0.1.5 -> 0.1.5
pod-login 0.2.0 -> 0.2.0
pod-pool 0.13.4 -> 0.14.0
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.11.0 -> 0.12.0
soak-check 0.1.5 -> 0.1.5

## 2.3.6

suite v0.20261221.1 -> v0.20261221.2
ci-box 0.3.2 -> 0.3.2
cistore 0.7.3 -> 0.7.3
dev-pod 1.4.0 -> 1.4.0
fomo 0.2.0 -> 0.2.0
fomo-agents 1.6.0 -> 1.6.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.3 -> 0.4.4
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.2.0 -> 0.2.1
needs-you 0.3.14 -> 0.3.14
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pm-check 0.1.1 -> 0.1.1
pod-check 0.1.5 -> 0.1.5
pod-login 0.2.0 -> 0.2.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.2 -> 0.11.0
soak-check 0.1.5 -> 0.1.5

## 2.3.5

suite v0.20261221.0 -> v0.20261221.1
ci-box 0.3.2 -> 0.3.2
cistore 0.7.2 -> 0.7.3
dev-pod 1.3.0 -> 1.4.0
fomo 0.2.0 -> 0.2.0
fomo-agents 1.6.0 -> 1.6.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.3 -> 0.4.3
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.2.0
needs-you 0.3.14 -> 0.3.14
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pm-check 0.1.1 -> 0.1.1
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.2.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.2 -> 0.10.2
soak-check 0.1.5 -> 0.1.5

## 2.3.4

suite v0.20261220.6 -> v0.20261221.0
ci-box 0.3.1 -> 0.3.2
cistore 0.7.2 -> 0.7.2
dev-pod 1.2.7 -> 1.3.0
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.6.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.3 -> 0.4.3
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.14
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pm-check 0.1.1 -> 0.1.1
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.2 -> 0.10.2
soak-check 0.1.5 -> 0.1.5

## 2.3.3

The PM skill's start-up reads the sessions and their `pm` labels from the check (`fomo pm-check`) instead of reading them again with `hc ls` and `hc get`.

## 2.3.2

suite v0.20261220.5 -> v0.20261220.6
ci-box 0.3.0 -> 0.3.1
cistore 0.7.2 -> 0.7.2
dev-pod 1.2.7 -> 1.2.7
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.3 -> 0.4.3
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pm-check 0.1.0 -> 0.1.1
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.2 -> 0.10.2
soak-check 0.1.5 -> 0.1.5

## 2.3.1

suite v0.20261220.4 -> v0.20261220.5
ci-box 0.2.0 -> 0.3.0
cistore 0.7.2 -> 0.7.2
dev-pod 1.2.7 -> 1.2.7
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.3 -> 0.4.3
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pm-check 0.1.0 -> 0.1.0
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.2 -> 0.10.2
soak-check 0.1.5 -> 0.1.5

## 2.3.0

The PM skill's check is now the command `.fomo-bin/fomo pm-check`, with no arguments, on Windows, Mac and Linux. `skills/efiongs-fomo-pm/scripts/pm-check.ps1` is deleted.

A project whose card or allow rule names `pm-check.ps1` changes both when it installs this release: the command is `.fomo-bin/fomo pm-check` (Claude Code `PowerShell(.fomo-bin/fomo pm-check)` or `Bash(.fomo-bin/fomo pm-check)`; OpenCode a shell rule for it).

Every computer that runs a PM needs the folder `~/.config/efiongs-fomo/pm/` (`pm.toml`, `page.md`, `notes.md`). The PM asks the owner at its first check and writes `pm.toml`. Add `Read(~/.config/efiongs-fomo/pm/**)` and `Edit(~/.config/efiongs-fomo/pm/**)` to the allow rules (OpenCode: its file rules for that folder; PI needs none). A PM's existing page, at the path the project's card named, moves to `~/.config/efiongs-fomo/pm/page.md` (at most 3,000 bytes), and its how-to notes to `notes.md` (at most 2,000 bytes). A project's card keeps only its own rulings; what concerns the owner and the computer moves to `notes.md`.

The PM now also watches and messages every session labelled `pm=steer` in any space; it still interrupts and stops only its own space's sessions.

## 2.2.18

suite v0.20261220.3 -> v0.20261220.4
ci-box 0.1.0 -> 0.2.0
cistore 0.7.2 -> 0.7.2
dev-pod 1.2.6 -> 1.2.7
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.3 -> 0.4.3
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pm-check 0.1.0 -> 0.1.0
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.2 -> 0.10.2
soak-check 0.1.5 -> 0.1.5

## 2.2.17

suite v0.20261220.2 -> v0.20261220.3
ci-box 0.1.0 -> 0.1.0
cistore 0.7.2 -> 0.7.2
dev-pod 1.2.6 -> 1.2.6
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.3 -> 0.4.3
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pm-check (new) -> 0.1.0
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.2 -> 0.10.2
soak-check 0.1.5 -> 0.1.5

## 2.2.16

suite v0.20261220.1 -> v0.20261220.2
ci-box (new) -> 0.1.0
cistore 0.7.1 -> 0.7.2
dev-pod 1.2.5 -> 1.2.6
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.2 -> 0.4.3
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.2 -> 0.10.2
soak-check 0.1.5 -> 0.1.5

## 2.2.15

suite v0.20261220.0 -> v0.20261220.1
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.5 -> 1.2.5
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.1 -> 0.4.2
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.1 -> 0.10.2
soak-check 0.1.5 -> 0.1.5

## 2.2.14

suite v0.20261219.2 -> v0.20261220.0
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.5 -> 1.2.5
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.20 -> 0.1.20
landing 0.4.0 -> 0.4.1
linear 0.3.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.8 -> 0.1.8
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.2.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.10.0 -> 0.10.1
soak-check 0.1.5 -> 0.1.5

## 2.2.13

suite v0.20261219.1 -> v0.20261219.2
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.5 -> 1.2.5
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.20 -> 0.1.20
landing 0.3.0 -> 0.4.0
linear 0.2.0 -> 0.3.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.7 -> 0.1.8
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.1.0 -> 0.2.0
release 0.1.0 -> 0.1.0
review 0.9.7 -> 0.10.0
soak-check 0.1.5 -> 0.1.5

## 2.2.12

suite v0.20261219.0 -> v0.20261219.1
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.5 -> 1.2.5
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.20 -> 0.1.20
landing 0.2.0 -> 0.3.0
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.13 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.6 -> 0.1.7
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.4 -> 0.13.4
quality 0.1.0 -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.6 -> 0.9.7
soak-check 0.1.5 -> 0.1.5

## 2.2.11

suite v0.20261218.4 -> v0.20261219.0
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.4 -> 1.2.5
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.19 -> 0.1.20
landing 0.1.2 -> 0.2.0
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.12 -> 0.3.13
pages 0.1.0 -> 0.1.0
plan 0.1.6 -> 0.1.6
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.3 -> 0.13.4
quality 0.1.0 -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.5 -> 0.9.6
soak-check 0.1.5 -> 0.1.5

## 2.2.10

suite v0.20261218.3 -> v0.20261218.4
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.4 -> 1.2.4
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.19 -> 0.1.19
landing 0.1.1 -> 0.1.2
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.12 -> 0.3.12
pages 0.1.0 -> 0.1.0
plan 0.1.6 -> 0.1.6
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.3 -> 0.13.3
quality 0.1.0 -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.5 -> 0.9.5
soak-check 0.1.5 -> 0.1.5

## 2.2.9

suite v0.20261218.2 -> v0.20261218.3
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.3 -> 1.2.4
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.18 -> 0.1.19
landing 0.1.0 -> 0.1.1
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.11 -> 0.3.12
pages 0.1.0 -> 0.1.0
plan 0.1.6 -> 0.1.6
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.2 -> 0.13.3
quality 0.1.0 -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.4 -> 0.9.5
soak-check 0.1.5 -> 0.1.5

## 2.2.8

suite v0.20261218.1 -> v0.20261218.2
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.3 -> 1.2.3
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.18 -> 0.1.18
landing 0.1.0 -> 0.1.0
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.10 -> 0.3.11
pages 0.1.0 -> 0.1.0
plan 0.1.6 -> 0.1.6
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.2 -> 0.13.2
quality 0.1.0 -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.4 -> 0.9.4
soak-check 0.1.5 -> 0.1.5

## 2.2.7

suite v0.20261218.0 -> v0.20261218.1
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.2 -> 1.2.3
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.17 -> 0.1.18
landing (new) -> 0.1.0
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.9 -> 0.3.10
pages 0.1.0 -> 0.1.0
plan 0.1.5 -> 0.1.6
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.1 -> 0.13.2
quality 0.1.0 -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.3 -> 0.9.4
soak-check 0.1.5 -> 0.1.5

## 2.2.6

suite v0.20261217.2 -> v0.20261218.0
cistore 0.7.1 -> 0.7.1
dev-pod 1.2.1 -> 1.2.2
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.17 -> 0.1.17
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.9 -> 0.3.9
pages 0.1.0 -> 0.1.0
plan 0.1.5 -> 0.1.5
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.13.0 -> 0.13.1
quality 0.1.0 -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.3 -> 0.9.3
soak-check 0.1.5 -> 0.1.5

## 2.2.5

`efiongs-fomo-pm`: the PM heartbeat runs about every 15 minutes, off the `:00` minute (e.g. `7-59/15 * * * *`), instead of every 5. A running PM keeps its old heartbeat until it is started again.

## 2.2.4

suite v0.20261217.1 -> v0.20261217.2
cistore 0.7.0 -> 0.7.1
dev-pod 1.2.0 -> 1.2.1
fomo 0.2.0 -> 0.2.0
fomo-agents 1.5.0 -> 1.5.0
job-runner 0.1.16 -> 0.1.17
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.8 -> 0.3.9
pages 0.1.0 -> 0.1.0
plan 0.1.5 -> 0.1.5
pod-check 0.1.5 -> 0.1.5
pod-login 0.1.0 -> 0.1.0
pod-pool 0.12.2 -> 0.13.0
quality 0.1.0 -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.2 -> 0.9.3
soak-check 0.1.5 -> 0.1.5

## 2.2.3

suite v0.20261217.0 -> v0.20261217.1
cistore 0.7.0 -> 0.7.0
dev-pod 1.1.0 -> 1.2.0
fomo 0.2.0 -> 0.2.0
fomo-agents 1.4.0 -> 1.5.0
job-runner 0.1.16 -> 0.1.16
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.8 -> 0.3.8
pages 0.1.0 -> 0.1.0
plan 0.1.5 -> 0.1.5
pod-check 0.1.5 -> 0.1.5
pod-login (new) -> 0.1.0
pod-pool 0.12.1 -> 0.12.2
quality 0.1.0 -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.1 -> 0.9.2
soak-check 0.1.5 -> 0.1.5

## 2.2.2

suite v0.20261216.2 -> v0.20261217.0
cistore 0.7.0 -> 0.7.0
dev-pod 1.1.0 -> 1.1.0
fomo 0.2.0 -> 0.2.0
fomo-agents 1.4.0 -> 1.4.0
job-runner 0.1.16 -> 0.1.16
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.8 -> 0.3.8
pages 0.1.0 -> 0.1.0
plan 0.1.5 -> 0.1.5
pod-check 0.1.5 -> 0.1.5
pod-pool 0.12.1 -> 0.12.1
quality (new) -> 0.1.0
release 0.1.0 -> 0.1.0
review 0.9.1 -> 0.9.1
soak-check 0.1.5 -> 0.1.5

## 2.2.1

`efiongs-fomo-pm` starts every tab, not only orchestration tabs, with `fomo-agents run <harness> --`, keeping the `--` when no flags follow (Herdr appends the task, which the launcher refuses before `--`), and reads the new tab once to catch a failed start. The OpenCode argv gains its `--`.

## 2.2.0

One admission rule for local card invariants, asked only by the map steward: executors and refinement no longer propose invariants.
The PR report shows a `Risk:` line under each quoted invariant kept at MEDIUM or HIGH.
The broad map audit leaves every invariant list as it is.
New `references/invariant-audit-prompt.md` in `efiongs-fomo-map`: a decide-only audit of one card's invariant list. Nothing runs it yet: the job that runs it and the tool that checks and applies its decisions are to follow, so existing invariant lists are not audited until they ship.
Executors no longer report `Proposed invariants:`: a project whose own cards name that report item should update them.

## 2.1.1

suite v0.20261216.1 -> v0.20261216.2
cistore 0.7.0 -> 0.7.0
dev-pod 1.1.0 -> 1.1.0
fomo 0.1.2 -> 0.2.0
fomo-agents 1.3.1 -> 1.4.0
job-runner 0.1.16 -> 0.1.16
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.8 -> 0.3.8
pages 0.1.0 -> 0.1.0
plan 0.1.5 -> 0.1.5
pod-check 0.1.5 -> 0.1.5
pod-pool 0.12.1 -> 0.12.1
release (new) -> 0.1.0
review 0.9.1 -> 0.9.1
soak-check 0.1.5 -> 0.1.5

## 2.1.0

The pages skill now runs the suite's Go tool, `.fomo-bin/fomo pages`, with no Python; the Python script is gone.
A `credential_helper` in `efiongs-fomo-pages.toml` that names `{python}` must change before you install: the tool no longer fills it, so publishing exits 3 and nothing is published. `{checkout}` still works.
The tool is built for Windows x86-64, Linux x86-64 and macOS arm64. On Intel Macs, Linux arm64 and Windows arm64 the launcher exits 2 and the session attaches the file instead.

## 2.0.3

suite v0.20261216.0 -> v0.20261216.1
cistore 0.7.0 -> 0.7.0
dev-pod 1.1.0 -> 1.1.0
fomo 0.1.2 -> 0.1.2
fomo-agents 1.3.1 -> 1.3.1
job-runner 0.1.16 -> 0.1.16
linear 0.2.0 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.8 -> 0.3.8
pages (new) -> 0.1.0
plan 0.1.5 -> 0.1.5
pod-check 0.1.5 -> 0.1.5
pod-pool 0.12.1 -> 0.12.1
review 0.9.1 -> 0.9.1
soak-check 0.1.5 -> 0.1.5

## 2.0.2

suite v0.20261215.7 -> v0.20261216.0
cistore 0.7.0 -> 0.7.0
dev-pod 1.1.0 -> 1.1.0
fomo 0.1.2 -> 0.1.2
fomo-agents 1.3.1 -> 1.3.1
job-runner 0.1.16 -> 0.1.16
linear 0.1.1 -> 0.2.0
map-check 1.8.1 -> 1.8.1
model-use 0.1.0 -> 0.1.0
needs-you 0.3.8 -> 0.3.8
plan 0.1.5 -> 0.1.5
pod-check 0.1.5 -> 0.1.5
pod-pool 0.12.1 -> 0.12.1
review 0.9.1 -> 0.9.1
soak-check 0.1.5 -> 0.1.5

## 2.0.1

suite v0.20261215.6 -> v0.20261215.7
cistore 0.6.1 -> 0.7.0
dev-pod 1.0.1 -> 1.1.0
fomo 0.1.1 -> 0.1.2
fomo-agents 1.3.0 -> 1.3.1
job-runner 0.1.15 -> 0.1.16
linear 0.1.0 -> 0.1.1
map-check 1.8.0 -> 1.8.1
model-use (new) -> 0.1.0
needs-you 0.3.7 -> 0.3.8
plan 0.1.4 -> 0.1.5
pod-check 0.1.4 -> 0.1.5
pod-pool 0.12.0 -> 0.12.1
review 0.9.0 -> 0.9.1
soak-check 0.1.4 -> 0.1.5

## 2.0.0

The Linear client is now the Factory's Go tool: every skill, template and guide runs `.fomo-bin/fomo linear [--json] <command>` from the project or worktree root, with the same commands, options, text output, `--json` data and exit codes as before. `skills/efiongs-fomo-linear/scripts/linear.py` and `linear_stand_in.py` are gone, with their tests (the Go tool carries its own); Python is no longer needed for the Linear client. The skill's "From Python" import section is replaced by "From a script", which runs `--json list --team KEY --open --full [--all-pages]` (open issues) or `--json list --team KEY --all-pages --label NAME...` (labelled issues in any status). The stand-in Linear server for trials is gone with `linear_stand_in.py`; `LINEAR_API_URL` still points the client at a test's own stand-in.

To install: the project's tools pin must name a suite release that has `linear` (this release carries the pin of suite v0.20261215.6); a project on `^1` keeps the Python client until it moves. Change any caller of `python <folder>/scripts/linear.py` to `.fomo-bin/fomo linear`.

`skills/efiongs-fomo-pm/scripts/pm-check.ps1`: the `-Python` and `-Client` options are removed; the script runs the client as the checkout's `.fomo-bin/fomo linear` (`-Checkout` names the checkout). Drop both options from a project's allow rule or saved command: until then PowerShell refuses the unknown options and the whole check fails before it runs.

## 1.2.7

suite v0.20261215.5 -> v0.20261215.6
cistore 0.6.1 -> 0.6.1
dev-pod 1.0.1 -> 1.0.1
fomo 0.1.1 -> 0.1.1
fomo-agents 1.3.0 -> 1.3.0
job-runner 0.1.15 -> 0.1.15
linear (new) -> 0.1.0
map-check 1.8.0 -> 1.8.0
needs-you 0.3.7 -> 0.3.7
plan 0.1.4 -> 0.1.4
pod-check 0.1.4 -> 0.1.4
pod-pool 0.12.0 -> 0.12.0
review 0.9.0 -> 0.9.0
soak-check 0.1.4 -> 0.1.4

## 1.2.6

suite v0.20261215.4 -> v0.20261215.5
cistore 0.6.0 -> 0.6.1
dev-pod 1.0.0 -> 1.0.1
fomo 0.1.1 -> 0.1.1
fomo-agents 1.3.0 -> 1.3.0
job-runner 0.1.14 -> 0.1.15
map-check 1.8.0 -> 1.8.0
needs-you 0.3.6 -> 0.3.7
plan 0.1.3 -> 0.1.4
pod-check 0.1.4 -> 0.1.4
pod-pool 0.11.1 -> 0.12.0
review 0.8.2 -> 0.9.0
soak-check 0.1.4 -> 0.1.4

## 1.2.5

suite v0.20261215.3 -> v0.20261215.4
cistore 0.6.0 -> 0.6.0
dev-pod 1.0.0 -> 1.0.0
fomo 0.1.1 -> 0.1.1
fomo-agents 1.3.0 -> 1.3.0
job-runner 0.1.14 -> 0.1.14
map-check 1.8.0 -> 1.8.0
needs-you 0.3.5 -> 0.3.6
plan 0.1.3 -> 0.1.3
pod-check 0.1.4 -> 0.1.4
pod-pool 0.11.0 -> 0.11.1
review 0.8.2 -> 0.8.2
soak-check 0.1.4 -> 0.1.4

## 1.2.4

suite v0.20261215.2 -> v0.20261215.3
cistore 0.6.0 -> 0.6.0
dev-pod 1.0.0 -> 1.0.0
fomo 0.1.1 -> 0.1.1
fomo-agents 1.3.0 -> 1.3.0
job-runner 0.1.14 -> 0.1.14
map-check 1.8.0 -> 1.8.0
needs-you 0.3.5 -> 0.3.5
plan 0.1.2 -> 0.1.3
pod-check 0.1.4 -> 0.1.4
pod-pool 0.11.0 -> 0.11.0
review 0.8.2 -> 0.8.2
soak-check 0.1.4 -> 0.1.4

## 1.2.3

suite v0.20261215.1 -> v0.20261215.2
cistore 0.6.0 -> 0.6.0
dev-pod 1.0.0 -> 1.0.0
fomo 0.1.1 -> 0.1.1
fomo-agents 1.3.0 -> 1.3.0
job-runner 0.1.14 -> 0.1.14
map-check 1.8.0 -> 1.8.0
needs-you 0.3.5 -> 0.3.5
plan 0.1.1 -> 0.1.2
pod-check 0.1.4 -> 0.1.4
pod-pool 0.11.0 -> 0.11.0
review 0.8.2 -> 0.8.2
soak-check 0.1.4 -> 0.1.4

## 1.2.2

The map skill and the card format call the Go launcher: `.fomo-bin/fomo map-check check` (and `coupling`, `cards --json`, `lookup`, `queue`) from the project root, in place of `python <skill>/scripts/tools.py run map-check ...`; the sample `AGENTS.md` says the same. `fomo-agents install` places `.fomo-bin/fomo` (needs a suite whose pin names `fomo`; until then, and for the landing's callers, the Python `tools.py` still works). The joining guide has a one-line first download for `sh` and for PowerShell that fetches `fomo`, checks its sha256 against the release's manifest and runs `fomo fomo-agents install`. The package's pin workflow runs `fomo pin` of the tag it pins.

## 1.2.1

suite v0.20261214.3 -> v0.20261215.1
cistore 0.6.0 -> 0.6.0
dev-pod 1.0.0 -> 1.0.0
fomo (new) -> 0.1.1
fomo-agents 1.2.0 -> 1.3.0
job-runner 0.1.14 -> 0.1.14
map-check 1.7.2 -> 1.8.0
needs-you 0.3.5 -> 0.3.5
plan (new) -> 0.1.1
pod-check 0.1.4 -> 0.1.4
pod-pool 0.11.0 -> 0.11.0
review 0.8.2 -> 0.8.2
soak-check 0.1.4 -> 0.1.4

## 1.2.0

The PR report has a fixed section `Invariants, as on the cards`, after "What's new": it quotes each card invariant the branch adds or changes exactly as written on the card, or says "None". `plan submit` (final) refuses a review file without it. The orchestration skill's shipping text and the report example have it.

## 1.1.1

The package's tools pin moves from suite v0.20261213.4 to v0.20261214.3 (`tools.py pin`): cistore 0.5.0 to 0.6.0 and fomo-agents 1.1.0 to 1.2.0; dev-pod, job-runner, map-check, needs-you, pod-check, pod-pool, review and soak-check are unchanged.

Changes to know, from the suite's changelogs:
* cistore 0.6.0: `cistore report FILE --token-file F` sends a report straight to the broker named in F with that token (a report-only token will do), as `progress --token-file` does: no session and no tailnet join. `report` now exits as `progress` does: 0 sent, 1 try again, 3 refused for good; a file that is not a report was exit 1 and is now 3.
* fomo-agents 1.2.0: where PI is signed in with a ChatGPT login only (`openai-codex`, no `openai`), `install` and `run pi` give PI `openai-codex/<id>` for each `openai/<id>` in `factory.toml`. The placed layout is now 3, so the first `run` or `install` after upgrading places `.fomo/` again.
* fomo-agents 1.1.1 and 1.1.2: Python bytecode beside the placed scripts no longer makes `.fomo/` be placed again; the model check warns, rather than failing, when a harness has no login for a model's provider.

## 1.1.0

The pages client puts a page for an issue key under that key's team folder (`ABC-12` goes to `ABC/ABC-12/`) from any checkout; a name that is no issue key, and `list` with no issue, keep the settings file's `team`. A team that is a Windows device name is refused. The Linear client has `unlink ISSUE URL`, which removes the issue's attachment at that address; the stand-in answers it.

## 1.0.1

The PM skill starts every orchestration tab (Claude Code, PI, OpenCode) through `fomo-agents run <harness> -- <flags>`, so the session loads the project's `.fomo/`; a project whose card names its own wrapper for `fomo-agents` uses that command instead.

## 1.0.0

One install route: project mode. `fomo-agents` places this package in the project's git-ignored `.fomo/` folder, and `fomo-agents run claude|opencode|pi [-- args]` starts a session with `.fomo/` loaded and the orchestrator model `factory.toml` names. `docs/joining.md` documents that route and nothing else; start there. `docs/templates/factory.toml` has a commented `[agents]` sample with `package = "^1.0.0"`: a caret range takes every release except a breaking one (it matches from this release, 1.0.0, on, so until then a project with that range gets an error naming the releases). The route needs `fomo-agents` 1.1.0 or later (`run`, and a `.fomo/` that `--plugin-dir` loads, exist from 1.0.0; the OpenCode model behaviour below from 1.1.0). The optional PM skill comes with `optional = ["efiongs-fomo-pm"]`.

Removed: the Claude Code plugin route (`.claude-plugin/marketplace.json`; `claude plugin marketplace add` and `claude plugin install fomo@fomo`), the PI package route (`pi install git:...`) and the plain copy route. A project that used one of them moves to `fomo-agents install`, and removes a tracked Claude Code `extraKnownMarketplaces.fomo` or `enabledPlugins["fomo@fomo"]` setting and `env.CLAUDE_CODE_SYNC_PLUGIN_INSTALL` (`fomo-agents check` warns about the first two). Claude Code loads `.fomo/` with `--plugin-dir .fomo`, which `run` passes, and registers nothing in the Claude Code home. Skills and agents keep their `fomo:<name>` names there. `package.json` stays (its `pi-package` keyword goes: nothing reads it): `fomo-agents` reads it as its list of what to place. The guide no longer says to add a `model` line to an installed agent file: models come from `[agents]`.

The package's tools pin moves from suite v0.20261213.0 to v0.20261213.4 (`tools.py pin`): cistore 0.4.1 to 0.5.0, dev-pod 0.7.0 to 1.0.0, fomo-agents 0.2.1 to 1.1.0, job-runner 0.1.13 to 0.1.14, needs-you 0.3.4 to 0.3.5, pod-pool 0.10.1 to 0.11.0, review 0.8.1 to 0.8.2; map-check, pod-check and soak-check are unchanged.

Changes to know, from the suite's changelogs:
* fomo-agents 1.1.0: OpenCode, the interactive app included, starts its `build` and `plan` agents on `[agents.opencode] model`, set by the placed plugin; `run opencode` adds no `--model`, and OpenCode's own default model is never set. A project whose `opencode.json` sets `model`, or that defines `build` or `plan` itself, keeps its own. `[agents.opencode.models]` also takes the built-in subagents `explore` and `general` (a project that defines them keeps its own); without a line they run on OpenCode's default model, not the orchestrator's. The tree layout is now 2, so an existing `.fomo/` is placed again by the next `run` or `install`. Claude Code and PI are unchanged.
* fomo-agents 1.0.0: the home-folder mode and `--user-settings` are gone (exit 2); `--ref` stays refused, so an unreleased package cannot be placed. Its leftovers are not cleaned: on a machine that ran the home mode, delete by hand `~/.claude/skills/efiongs-fomo-*` and `~/.claude/agents/efiongs-fomo-*`, the `skills` and `agents` folders it placed under `~/.config/opencode`, `~/.pi/agent/skills` and `~/.pi/agent/agents` with `~/.pi/agent/efiongs-fomo/` and its `extensions` entry in `~/.pi/agent/settings.json`, and `~/.fomo-agents/placed.json`. `run` passes the orchestrator model to Claude Code and PI on the command line. A `.fomo/` from an older layout is placed again by the next `install` or `run`.
* dev-pod 1.0.0: `dev-pod up` no longer passes `--user-settings`, so a pod no longer gets the orchestrator model in the work user's settings. A pod session loads `.fomo/` and gets that model only through `fomo-agents run <harness>`; started plainly, a harness uses its default model, and `claude` needs `--plugin-dir .fomo`.
* dev-pod 0.9.0: `dev-pod up` runs `fomo-agents install` as the work user for every repository in `repos` whose `factory.toml` has `[agents]`, and no home-folder install; on a pod, a repository without the tracked OpenCode and PI pointer settings gets no workflow in those harnesses (`fomo-agents check` names them); Claude Code needs no pointer and gets it through `run`. `up --json` `package` can be a comma-separated list of tags, one per repository.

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
