PATCH

* The sample `factory.toml` has the `[plan]` table, without which `plan new`, `plan submit` and the Monitor refuse a project. A project that copied the sample before adds `[plan]` with `worktrees` and `base`.
* The joining guide names what a machine needs first, the four places a login is looked up, `[plan]`, the first `plan new` and the Monitor's `monitor.toml`. It says which Windows and Mac lines are not tried.
