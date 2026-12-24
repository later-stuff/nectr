#!/bin/sh
# Builds bin/nectr for every Apple Silicon Mac, not only the one building it.
set -eu
cd "$(dirname "$0")/.."
mkdir -p bin
BLOOD_CPU=generic blood build --release nectr.main -o ./bin/nectr
