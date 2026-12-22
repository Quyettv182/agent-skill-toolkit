#!/usr/bin/env bash
set -eu

here="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
case "${OSTYPE:-}" in
    msys*|cygwin*)
        if command -v py >/dev/null 2>&1; then
            exec py -3 "$here/install.py" "$@"
        fi
        ;;
esac
for interpreter in python3 python; do
    if command -v "$interpreter" >/dev/null 2>&1; then
        exec "$interpreter" "$here/install.py" "$@"
    fi
done
echo "Python 3.10 or later is required." >&2
exit 1
