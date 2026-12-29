#!/bin/sh
# Fetch the exact edition used for page coordinates and figure extraction.
set -eu
cd "$(dirname "$0")/.."
pdf=thermodynamics-free-textbook.pdf
revision=6a42e1e7ead841e478e26c9d1a9897255986bb2f
digest=fce918211c7648002334f4c098868e8d105eaddbb1bb49c1ea4361039a2f196d

verify() {
    printf '%s  %s\n' "$digest" "$1" | sha256sum -c -
}

if [ -e "$pdf" ]; then
    verify "$pdf"
    exit 0
fi

tmp=$(mktemp "./$pdf.XXXXXX")
trap 'rm -f "$tmp"' EXIT
curl -fLsS --retry 3 "https://raw.githubusercontent.com/QuadriviumPress/thermodynamics/$revision/$pdf" -o "$tmp"
verify "$tmp"
ln "$tmp" "$pdf"
