#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# Activate the project's Python environment before running this script.
python build_figures.py
pandoc final_report.md --standalone --citeproc --number-sections --to=latex -o final_report.tex
report_build_dir=$(mktemp -d /tmp/agent-eval-final-report.XXXXXX)
trap 'rm -rf "$report_build_dir"' EXIT
if ! pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$report_build_dir" final_report.tex > "$report_build_dir/build.log"; then
    cat "$report_build_dir/build.log"
    exit 1
fi
if ! pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$report_build_dir" final_report.tex >> "$report_build_dir/build.log"; then
    cat "$report_build_dir/build.log"
    exit 1
fi
cp "$report_build_dir/final_report.pdf" final_report.pdf
printf 'Built final_report/final_report.pdf\n'
