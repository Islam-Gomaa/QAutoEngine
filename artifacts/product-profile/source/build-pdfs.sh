#!/bin/sh
# Rebuilds both product-profile PDFs from the HTML sources in this folder.
# 1. build-ar-en.py regenerates the Arabic diagrams and profile-ar-en.html from the template.
# 2. Google Chrome (headless) prints each page to A4 landscape PDF.
# 3. export-markdown.py regenerates the Markdown companions from the same HTML.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="$HERE/.."
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
python3 "$HERE/build-ar-en.py"
print_pdf() {
  "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files \
    --virtual-time-budget=8000 --print-to-pdf="$2" "file://$1" 2>/dev/null
}
print_pdf "$HERE/profile.html" "$OUT/QA-Engine-Product-Profile.pdf"
print_pdf "$HERE/profile-ar-en.html" "$OUT/QA-Engine-Product-Profile-AR-EN.pdf"
python3 "$HERE/export-markdown.py"
echo "built QA-Engine-Product-Profile.pdf and QA-Engine-Product-Profile-AR-EN.pdf"
