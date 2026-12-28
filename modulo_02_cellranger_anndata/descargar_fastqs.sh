#!/usr/bin/env bash
set -euo pipefail

URL="https://cf.10xgenomics.com/samples/cell-exp/3.0.0/pbmc_1k_v3/pbmc_1k_v3_fastqs.tar"
ARCHIVO="pbmc_1k_v3_fastqs.tar"

cd "$(dirname "$0")"

if [ ! -f "$ARCHIVO" ]; then
  echo "Descargando $ARCHIVO (5.2 GB) desde 10x Genomics..."
  if command -v curl >/dev/null 2>&1; then
    curl -L --fail --progress-bar -o "$ARCHIVO" "$URL"
  elif command -v wget >/dev/null 2>&1; then
    wget -O "$ARCHIVO" "$URL"
  else
    echo "Error: necesitas curl o wget instalado." >&2
    exit 1
  fi
else
  echo "$ARCHIVO ya existe, omitiendo descarga."
fi

echo "Extrayendo $ARCHIVO..."
tar -xvf "$ARCHIVO"
echo "Listo: archivos en $(pwd)/pbmc_1k_v3_fastqs/"
