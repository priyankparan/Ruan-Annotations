#!/usr/bin/env bash
set -euo pipefail

mkdir -p ../assets
cd circuitikz

for f in Figure-*.tex; do
  base="${f%.tex}"
  echo "Compiling $f -> ../assets/${base}.png"
  pdflatex -interaction=nonstopmode -halt-on-error "$f" > /dev/null
  pdftoppm -png -r 300 -singlefile "${base}.pdf" "../assets/${base}"
  rm -f "${base}.aux" "${base}.log" "${base}.pdf"
done

echo "All circuitikz schematics compiled to 300 DPI PNG!"
