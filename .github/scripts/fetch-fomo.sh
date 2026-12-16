#!/bin/sh
# Fetches the `fomo` of a suite release into DEST, after checking its sha256 against that release's manifest.json.
#   fetch-fomo.sh RELEASES_URL latest|TAG PLATFORM_KEY DEST
# Exit 0: DEST holds the checked program. 4: that suite has no fomo for the platform (a suite before the launcher
# existed); nothing is written. 2: a failed download or a sha256 that is not the manifest's; nothing is left at DEST.
# The documented first-download line in docs/joining.md does the same in one line; tests/pkgtests/firstdownload_test.go runs both.
set -eu
releases=$1 ref=$2 key=$3 dest=$4
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$ref" = latest ]; then base="$releases/latest/download"; else base="$releases/download/$ref"; fi
curl -fsSL "$base/manifest.json" -o "$work/manifest.json" || { echo "could not download $base/manifest.json" >&2; exit 2; }
suite=$(awk -F'"' '/^  "suite"/{print $4}' "$work/manifest.json")
# name and sha256 of the fomo file for the platform, from the manifest's own layout (two-space indent, one key a line)
set -- $(awk -v k="\"$key\"" '/^    "fomo": \{/{t=1;next} t&&/^    "/{t=0} t&&index($0,k)&&/\{/{f=1;next} f&&/"name"/{split($0,a,"\"");n=a[4]} f&&/"sha256"/{split($0,a,"\"");print n,a[4];exit}' "$work/manifest.json")
if [ $# -ne 2 ]; then echo "suite $suite has no fomo for $key" >&2; exit 4; fi
curl -fsSL "$releases/download/$suite/$1" -o "$work/fomo" || { echo "could not download $releases/download/$suite/$1" >&2; exit 2; }
got=$( (sha256sum "$work/fomo" 2>/dev/null || shasum -a 256 "$work/fomo") | cut -d' ' -f1)
if [ "$got" != "$2" ]; then echo "refused $1: its sha256 is $got, the manifest says $2" >&2; exit 2; fi
chmod +x "$work/fomo"
mkdir -p "$(dirname "$dest")"
mv "$work/fomo" "$dest"
