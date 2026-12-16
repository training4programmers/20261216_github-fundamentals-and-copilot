#!/usr/bin/env bash
#
# entrypoint.sh: runs INSIDE the container (see Dockerfile).
#
# Converts every Markdown slide deck in $SLIDES_DIR/md into:
#   1. $SLIDES_DIR/pptx/<name>.pptx        (Marp)
#   2. $SLIDES_DIR/pdf/<name>.pdf          (Marp / headless Chrome)
# and removes any pptx or pdf in those folders that no longer has a deck.
#
# The course has one deck (md/GitHub-Fundamentals-and-Copilot-Slides.md), so the class zip
# ships one slide PDF. Each deck is first run through preprocess.mjs, which
# converts the authored convention (YAML front matter, `#`/`##` headings, no
# `---`) into Marp-ready Markdown.
#
# Env vars (all optional):
#   SLIDES_DIR      root slides dir mounted into the container (default /work)
#   THEME           path to the Marp theme CSS (default $SLIDES_DIR/utils/courseware.css)

set -euo pipefail

SLIDES_DIR="${SLIDES_DIR:-/work}"
MD_DIR="$SLIDES_DIR/md"
PPTX_DIR="$SLIDES_DIR/pptx"
PDF_DIR="$SLIDES_DIR/pdf"
THEME="${THEME:-$SLIDES_DIR/utils/courseware.css}"

MARP="node /home/marp/.cli/marp-cli.js"
SRC_DIR="$(mktemp -d)"   # preprocessed Marp Markdown lands here

mkdir -p "$PPTX_DIR" "$PDF_DIR"

if [ ! -f "$THEME" ]; then
    echo "ERROR: theme not found at $THEME" >&2
    exit 1
fi

shopt -s nullglob
md_files=("$MD_DIR"/*.md)
if [ ${#md_files[@]} -eq 0 ]; then
    echo "ERROR: no .md files found in $MD_DIR" >&2
    exit 1
fi

echo "==> [1/3] Preprocess (authored Markdown -> Marp Markdown)"
for md in "${md_files[@]}"; do
    base="$(basename "$md" .md)"
    printf '    %-40s -> src/%s.md\n' "$base.md" "$base"
    node /usr/local/bin/preprocess.mjs "$md" > "$SRC_DIR/$base.md"
done

echo "==> [2/3] Marp -> PPTX + PDF"
for md in "${md_files[@]}"; do
    base="$(basename "$md" .md)"
    printf '    %-40s -> pptx/%s.pptx + pdf/%s.pdf\n' "$base.md" "$base" "$base"
    $MARP "$SRC_DIR/$base.md" --theme-set "$THEME" --allow-local-files \
        --pptx --output "$PPTX_DIR/$base.pptx"
    $MARP "$SRC_DIR/$base.md" --theme-set "$THEME" --allow-local-files \
        --pdf  --output "$PDF_DIR/$base.pdf"
done

echo "==> [3/3] Remove outputs whose deck is gone"
for out in "$PPTX_DIR"/*.pptx "$PDF_DIR"/*.pdf; do
    base="$(basename "${out%.*}")"
    if [ ! -f "$MD_DIR/$base.md" ]; then
        printf '    removed %s\n' "${out#"$SLIDES_DIR"/}"
        rm -f "$out"
    fi
done

rm -rf "$SRC_DIR"

echo "==> Done."
echo "    pptx/ : $(find "$PPTX_DIR" -maxdepth 1 -name '*.pptx' | wc -l) file(s)"
echo "    pdf/  : $(find "$PDF_DIR" -maxdepth 1 -name '*.pdf' | wc -l) file(s)"
