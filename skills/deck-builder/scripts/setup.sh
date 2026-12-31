#!/usr/bin/env bash
# One-time setup for the deck-builder rendering kit.
# Installs Playwright, Pillow and openpyxl, downloads a browser (Chromium) only when none is installed, and downloads the Roboto Condensed font
# (SIL Open Font Licence 1.1) and the Tabler icon set (MIT), and the outlines of countries (public domain data, ISC package) into ~/.ecd (or $ECD_HOME).
# Nothing else is downloaded, and no data leaves the machine.
set -e
ECD="${ECD_HOME:-$HOME/.ecd}"
PY=()
try() { [ ${#PY[@]} -gt 0 ] || { "$@" -c 'import sys; sys.exit(sys.version_info < (3, 9))' >/dev/null 2>&1 && PY=("$@"); } || true; }
try python3; try python; try py -3       # on Windows, python3 may be a shortcut to the Store that runs nothing
for f in "${LOCALAPPDATA:-/none}"/Programs/Python/Python3*/python.exe "${PROGRAMFILES:-/none}"/Python3*/python.exe; do try "$f"; done
if [ ${#PY[@]} -eq 0 ]; then echo "Python 3.9 or later is needed. Install it from python.org, open a new session and run this again." >&2; exit 1; fi
mkdir -p "$ECD/fonts"
[ -d "$ECD/venv" ] || "${PY[@]}" -m venv "$ECD/venv"
PY="$ECD/venv/bin/python"; [ -f "$PY" ] || PY="$ECD/venv/Scripts/python.exe"
"$PY" -m pip install --quiet playwright pillow openpyxl
CHROME=""
for b in google-chrome google-chrome-stable chromium chromium-browser; do command -v "$b" >/dev/null 2>&1 && "$b" --version >/dev/null 2>&1 && { CHROME=$(command -v "$b"); break; }; done
if [ -n "$CHROME" ]; then echo "$CHROME" > "$ECD/chrome"; else rm -f "$ECD/chrome"; "$PY" -m playwright install chromium; fi
tmp=$(mktemp -d)
cd "$tmp"
get() {  # npm when it is installed, otherwise the same package from the npm registry with curl
  rm -rf package
  if command -v npm >/dev/null; then npm pack --silent "$1@$2" >/dev/null && tar -xzf ./*.tgz
  else
    v=$(curl -fsSL "https://registry.npmjs.org/$1" | "$PY" -c "import json,sys; d=json.load(sys.stdin)['versions']; k=[x for x in d if x.split('.')[0]=='$2' and '-' not in x]; print(d[max(k,key=lambda x:[int(n) for n in x.split('.')])]['dist']['tarball'])")
    curl -fsSL "$v" -o p.tgz && tar -xzf p.tgz
  fi
  rm -f ./*.tgz
}
get @tabler/icons 3
rm -rf "$ECD/icons" && mv package/icons "$ECD/icons" && cp package/LICENSE "$ECD/icons/LICENSE"
get @fontsource/roboto-condensed 5
cp package/files/roboto-condensed-latin-{300,400,700}-normal.woff2 "$ECD/fonts/"
cp package/LICENSE "$ECD/fonts/LICENSE"
get world-atlas 2
mkdir -p "$ECD/maps" && cp package/countries-10m.json "$ECD/maps/" && cp package/LICENSE* "$ECD/maps/" 2>/dev/null || true
cd / && rm -rf "$tmp"
echo "$PY" > "$ECD/ready"          # written last, so that a setup that broke off runs again
echo "Kit ready in $ECD. Run every script with: $PY ($(ls "$ECD/icons/outline" | wc -l) icons)"
