#!/usr/bin/env bash
# Build de rascunho (veredito): EPUB3 + PDF via Pandoc.
# Nunca publica: saída em dist/ (ignorado pelo Git) ou artefato de Actions.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
# Capítulos reais, se existirem localmente em privado/, têm prioridade;
# no GitHub público só existe o modelo.
shopt -s nullglob
privados=(manuscript/privado/*.md)
if [ ${#privados[@]} -gt 0 ]; then capitulos=("${privados[@]}"); else capitulos=(manuscript/capitulos/*.md); fi
echo "Capítulos no build: ${capitulos[*]}"
pandoc metadata.yaml "${capitulos[@]}" \
  --toc --toc-depth=2 --split-level=1 \
  --css=styles/epub.css \
  -o dist/tessalia-rascunho.epub
pandoc metadata.yaml "${capitulos[@]}" \
  --toc --standalone --css=styles/epub.css \
  -o dist/tessalia-rascunho.html
if command -v weasyprint >/dev/null; then
  weasyprint dist/tessalia-rascunho.html dist/tessalia-rascunho.pdf
elif command -v typst >/dev/null; then
  pandoc metadata.yaml "${capitulos[@]}" --toc --pdf-engine=typst \
    -o dist/tessalia-rascunho.pdf
else
  echo "AVISO: sem weasyprint/typst; PDF não gerado (EPUB ok)." >&2
fi
ls -lh dist/
