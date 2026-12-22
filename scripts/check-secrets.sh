#!/usr/bin/env sh
set -eu

files=$(git ls-files --cached --others --exclude-standard \
    | grep -E '(^|/)\.env($|\.)|(^|/)(id_rsa|id_ed25519)$|\.pem$|\.key$' || true)

for file in $files; do
    if [ "$file" = ".env.example" ]; then
        continue
    fi
    echo "Potential local secret file is staged or unignored; remove it before committing." >&2
    exit 1
done
