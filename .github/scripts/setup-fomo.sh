#!/bin/sh
# Puts the `fomo` of the suite that CHECKOUT's pin names on the PATH of the later steps of a workflow job.
#   setup-fomo.sh CHECKOUT
# `fomo` reads its pin only from the `.fomo/` beside its own folder, and the package keeps the pin at skills/..., so the
# program goes to $RUNNER_TEMP/x/.fomo-bin/fomo and $RUNNER_TEMP/x/.fomo is a link to CHECKOUT: the pin is that
# checkout's, never the folder the step runs in. Outside Actions (no RUNNER_TEMP, GITHUB_PATH) it uses a temp folder and prints the PATH to use. The program is checked against its release's manifest.json (fetch-fomo.sh).
set -eu
checkout=$(cd "$1" && pwd)
suite=$(jq -r .suite "$checkout/skills/efiongs-fomo-map/scripts/tools-manifest.json")
case "$suite" in
  v[0-9]*.[0-9]*) ;;
  *) echo "::error::'$suite' is not a suite tag"; exit 1 ;;
esac
root=${RUNNER_TEMP:-${TMPDIR:-/tmp}/setup-fomo-$(id -u)}/x
sh "$(dirname "$0")/fetch-fomo.sh" https://github.com/efi0ng/efiongs-fomo/releases "$suite" linux-amd64 "$root/.fomo-bin/fomo"
ln -sfn "$checkout" "$root/.fomo"
echo "fomo of suite $suite, pin of $checkout"
if [ -n "${GITHUB_PATH:-}" ]; then
  echo "$root/.fomo-bin" >> "$GITHUB_PATH"
else
  echo "Outside Actions: run PATH=\"$root/.fomo-bin:\$PATH\" fomo ..."
fi
