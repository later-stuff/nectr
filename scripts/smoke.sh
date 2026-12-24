#!/bin/sh
# Packs the npm package, installs it into an empty folder and runs it from there.
set -eu
cd "$(dirname "$0")/.."
version=$(node -p 'require("./package.json").version')
work=$(mktemp -d "${TMPDIR:-/tmp}/nectr-smoke.XXXXXX")
trap 'rm -rf "$work"' EXIT
# nectr wants a plain home path, and TMPDIR often ends in a slash.
work=$(cd "$work" && pwd -P)
npm pack --pack-destination "$work" >/dev/null
npm install --global --prefix "$work/prefix" --no-audit --no-fund "$work/nectr-$version.tgz" >/dev/null
nectr="$work/prefix/bin/nectr"

got=$("$nectr" --version)
[ "$got" = "nectr $version" ] || { echo "expected 'nectr $version', got '$got'" >&2; exit 1; }

# A home folder of its own, so this never looks at real files.
home="$work/home"
mkdir -p "$home/Library/Caches/old" "$home/.Trash"
echo data > "$home/Library/Caches/old/file"
touch -t 202001010000 "$home/Library/Caches/old/file"
HOME="$home" "$nectr" clean apps --apply --yes >/dev/null
[ ! -e "$home/Library/Caches/old" ] || { echo "clean moved nothing" >&2; exit 1; }
HOME="$home" "$nectr" undo >/dev/null
[ "$(cat "$home/Library/Caches/old/file")" = data ] || { echo "undo restored nothing" >&2; exit 1; }
echo "nectr $version installs, cleans and undoes"
