#!/bin/sh
# Build both libraries from clean inputs. Leave no compiled modules in the tree.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp Swirl.lean Oppose.lean Swirl.v Oppose.v "$work/"
cd "$work"

export ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1
export PATH="$(lean --print-prefix)/bin:$PATH"
export LEAN_PATH="$PWD"
lean --version
lean -DwarningAsError=true -o Swirl.olean Swirl.lean
lean -DwarningAsError=true -o Oppose.olean Oppose.lean
leanchecker -v Swirl Oppose
rocq --version
rocq c -q -Q . SwirlAudit Swirl.v
rocq c -q -Q . SwirlAudit Oppose.v
rocq check -silent -Q . SwirlAudit SwirlAudit.Swirl SwirlAudit.Oppose
