#!/usr/bin/env bash
# download_full_genomes.sh - fetch the complete genomes that the course uses only as derived tables.
# Usage: bash data/download_full_genomes.sh [output_dir]   (default: genomes_full/ in the current directory)
# Needs curl. Uses NCBI E-utilities efetch; a generic tool name, no personal e-mail.
set -euo pipefail
OUT="${1:-genomes_full}"
mkdir -p "$OUT"
EFETCH="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
fetch () {   # accession, name
  for fmt in fasta gbwithparts; do
    ext=$([ "$fmt" = fasta ] && echo fasta || echo gb)
    curl -sS --retry 3 "$EFETCH?db=nuccore&id=$1&rettype=$fmt&retmode=text&tool=cbbi504" -o "$OUT/$2.$ext"
    sleep 0.4
  done
  echo "$1 -> $OUT/$2.{fasta,gb}"
}
fetch NC_000913.3 ecoli_k12_NC_000913          # E. coli K-12 MG1655, 4,641,652 bp
fetch NC_002695.2 ecoli_o157_sakai_NC_002695   # E. coli O157:H7 Sakai chromosome, 5,498,578 bp
fetch NC_002128.1 ecoli_o157_pO157_NC_002128   # pO157 plasmid, 92,721 bp
fetch NC_000908.2 mgenitalium_NC_000908        # Mycoplasmoides genitalium G37
fetch NC_000912.1 mpneumoniae_NC_000912        # Mycoplasmoides pneumoniae M129
fetch NC_000963.1 rprowazekii_NC_000963        # Rickettsia prowazekii Madrid E
fetch NC_002677.1 mleprae_NC_002677            # Mycobacterium leprae TN
fetch NC_002528.1 buchnera_NC_002528           # Buchnera aphidicola APS
