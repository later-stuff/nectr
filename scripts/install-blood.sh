#!/bin/sh
# Installs the compiler version package.blood pins. For CI; the installer checks its download.
set -eu
cd "$(dirname "$0")/.."
version=$(sed -n 's/.*toolchain: "\([0-9.]*\)".*/\1/p' package.blood)
[ -n "$version" ] || { echo "package.blood names no toolchain" >&2; exit 1; }
script=$(mktemp)
trap 'rm -f "$script"' EXIT
curl -fsSL --retry 3 -o "$script" "https://github.com/anomalyco/blood/raw/v$version/tools/install/install.sh"
sh "$script" --version "$version"
[ -z "${GITHUB_PATH:-}" ] || echo "$HOME/.blood/bin" >> "$GITHUB_PATH"
