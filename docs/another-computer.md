# Add another computer

For a person whose Factory already runs: a central server, and a private **ops repository** with the box file, the settings and the encrypted secrets. This page gives one more computer, or one more user account on a computer, everything it needs to work with them. To set up a project instead, read [Joining](joining.md).

It takes two short runs on the new computer, with one on a computer that already works in between:

| | Where | What |
|---|---|---|
| 1 | the new computer | `set-up` makes its keys and prints one line |
| 2 | a computer that works | you add that line, and the secrets are encrypted for the new computer too |
| 3 | the new computer | `set-up` again fills in the settings, secrets and keys |

You copy no file between computers, and no private key leaves the computer that made it.

Words in `<...>` are yours to fill in. `<ops>` is the folder of the ops repository's clone.

## What the new computer needs first

* A supported system: macOS arm64, Windows x86-64 or Linux x86-64.
* The programs in [Joining, "What each machine supplies"](joining.md#what-each-machine-supplies): `git`, `curl`, `ssh`, `rg`, `fd` and [gitleaks](https://github.com/gitleaks/gitleaks/releases) 8.30.1 or newer.
  * On a Mac that already has Homebrew, a second user account does not find the programs Homebrew installed. Run this once in that account, then open a new Terminal window: `echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile`. To check, `command -v gh` prints `/opt/homebrew/bin/gh` when Homebrew installed `gh`.
* [Tailscale](https://tailscale.com/download), signed in to the same tailnet as the server. It belongs to the computer, so a second user account shares it.
* Your own GitHub login, which git can use to read the ops repository: with [GitHub's `gh`](https://cli.github.com) installed, `gh auth login` and then `gh auth setup-git`; or your SSH key. The computer cannot use an agent's GitHub App yet, since that key is one of the secrets it is about to get.

## 1. On the new computer: make its keys

Clone the ops repository, place the Factory's programs in it and run `set-up`. On a Mac or Linux:

```sh
git clone <the ops repository's address> <ops>
cd <ops>
f=$(mktemp) && curl -fsSL https://github.com/efi0ng/efiongs-fomo/releases/latest/download/first-download.sh -o "$f" && sh "$f" && rm "$f"
.fomo-bin/fomo hooks on
.fomo-bin/fomo ci-box computer set-up --box "$PWD/<the box file>" --name <name>
```

On Windows, clone it the same way and place the programs with the PowerShell lines in [Joining, "Install the workflow"](joining.md#install-the-workflow), step 1. Then:

```powershell
.fomo-bin\fomo hooks on
.fomo-bin\fomo ci-box computer set-up --box "$PWD\<the box file>" --name <name>
```

`<name>` is what the list calls this computer: lower-case letters, digits and hyphens. Leave `--name` out to use the computer's own name. **A second user account on a listed computer needs a name of its own, and gives it with `--name` at every `set-up`**: without it, `set-up` takes the computer's name, which is the first account's.

It prints one long line that starts with `ci-box computer add`, then says `this computer cannot open the secrets yet`. That is right at this point. Copy the **whole** line, from `ci-box` to the end. It holds public keys only, so you may send it to yourself by chat or mail.

## 2. On a computer that works: let it in

Do this yourself. The command refuses an agent, because a listed computer can open every secret.

Take an up-to-date clone of the ops repository, make a new branch, and paste the line after `.fomo-bin/fomo `:

```sh
cd <ops>
git switch main && git pull --ff-only && git switch -c add-<name>
.fomo-bin/fomo ci-box computer add <name> agent=... monitor=... owner=... driver=... "ssh=..." age=...
```

If it answers `the owner adds a computer, by hand, with no identity`, it also says where it found an agent's name. For the clone's `.env`, move that file out of the folder, run the command, then put it back. For the environment, run `unset FOMO_IDENTITY` first (PowerShell: `Remove-Item Env:FOMO_IDENTITY`). An empty value is not enough: the `.env` is then read.

If it answers that the keys of a listed computer `are REPLACED` and you meant to add a new one, the name is taken. Undo it with `git restore computers.toml secrets` and start again at step 1 with another `--name`.

The command adds the computer to `computers.toml` and encrypts the secrets again, for the listed computers and the new one. Commit both together and merge them by a pull request, like any other change there:

```sh
git add computers.toml secrets
git commit -m "Add <name>"
git push -u origin add-<name>
```

Once it is merged, give the list to the running server:

```sh
git switch main && git pull --ff-only
.fomo-bin/fomo ci-box box push
```

This restarts the server's sign-in service, which takes under a minute, and the other computers reconnect by themselves. It is refused while a test, review or landing runs: try again when that has ended.

## 3. On the new computer: fill it

```sh
cd <ops>
git pull --ff-only
.fomo-bin/fomo ci-box computer set-up --name <name>
```

It writes the settings, secrets, key files, word list and the Monitor's file, and the files that name the server. It needs no `--box` any more.

A project that checks commits for private words reads that word list. Tell git where it is, once for this account (on Linux the folder is `~/.config/efiongs-fomo`, on Windows `%LOCALAPPDATA%\efiongs-fomo`):

```sh
git config --global aft.denylist "$HOME/Library/Application Support/efiongs-fomo/denylist"
```

If an agent is to work on this computer, give the clone that agent's identity: a file `.env` in `<ops>` with the one line `FOMO_IDENTITY=<identity>`. Do the same in each project's clone.

## 4. Check

```sh
.fomo-bin/fomo ci-box computer status
.fomo-bin/fomo ci-box status
```

The first says `nothing is missing and nothing differs`. The second says `broker: answers` and `pool: answers`.

Then, if you want them, clone your projects and install the Monitor (`.fomo-bin/fomo monitor install`, on a Mac or Windows). When `set-up` says it found no copy of a project for the Monitor, `set-up --checkout "<project>=<absolute path>"` tells it where the clone is.

## When something stops

A refusal says what was not written. Put the cause right and run the same command again: keys that exist are never made twice.

| It says | Do this |
|---|---|
| `no box file: give --box` | Add `--box` with the box file's full path. Only the first run needs it. |
| `cannot tell whether <ops> is current (git fetch from origin failed there)` | Git cannot sign in to GitHub here. Set up your GitHub login, check it with `git fetch` in `<ops>`, then run the command again. |
| `<ops> is N commits behind GitHub` | `git pull --ff-only`, then again. |
| `this computer cannot open the secrets yet` | Before step 2, nothing: that is expected. After it, `git pull` here, since the clone is older than the merge. |
| `the list holds another age key for <name>` | For a second account, run it again with the `--name` you gave it in step 1. If that name is another computer's, choose a new one. Only if this account's own keys were lost and made anew, add it again with the line it printed now: that **replaces** the keys listed under the name. |
| `<server> is not on the tailnet` or `could not ask Tailscale` | Open Tailscale and sign in to the right tailnet. If the server itself is down, start it. |
| `... could not be read on <server>` | Run `ssh root@<server>` by hand to see the cause. Your tailnet must let you in as root. |
| `the tailnet gives the server no name` | Switch MagicDNS on in Tailscale's console, under DNS. |
| `differs, and is kept` | This computer already had another value. `set-up --take "<as printed>"` takes the repository's. |
| `pool: can't tell (no answer)` or `Authorization Violation` | The server does not have the list yet: run `box push` (step 2) from an up-to-date clone. |

**A server that will not start because its name is taken.** Computers find the server by name, so a start is refused while an old, dead machine still holds that name. The message names the machine. Delete it on the Machines page of Tailscale's console, then start again.

## Remove a computer

For a lost or sold computer, in this order:

1. **Delete its device on the Machines page of Tailscale's console.** Until then it can sign in to the server as root. For a user account on a computer you keep, delete the user account instead: every account there shares the computer's Tailscale, so until it is gone it can still sign in to the server as root.
2. On a computer that works, on a new branch of an up-to-date `<ops>`, run `.fomo-bin/fomo ci-box computer remove <name>`. It takes the computer off the list and encrypts the secrets again without it.
3. Merge that by a pull request, then run `ci-box box push`, as in step 2 above. From then on the server refuses that computer.
4. Replace each key that the command lists, at the service that gave it. The computer may hold copies, and no command here can take those back. If you still have the computer and deleted its files yourself, there is nothing to replace.

One user account's files are in the Factory's folders: `~/Library/Application Support/efiongs-fomo` on a Mac, `~/.config/efiongs-fomo` on Linux, and both `%LOCALAPPDATA%\efiongs-fomo` and `%APPDATA%\efiongs-fomo` on Windows. The projects' deploy keys are outside them, in the home folder at the paths that the box file's `deploy_key` lines give.
