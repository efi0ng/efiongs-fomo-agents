MINOR
The step executor and orchestration read a workflow run's result with the suite's new `plan runs` instead of waiting for what a passing run would make (an image tag, a release). It works on a dev pod, which has no `gh`. The App needs the Actions: Read-only permission.
