# Final project report

- [Research paper (PDF)](final_report.pdf): eight pages of main text, followed by references and an evidence/provenance appendix.
- [Editable Markdown](final_report.md): primary report source.
- [Generated LaTeX](final_report.tex): compiled paper source.
- [Evidence inventory](evidence_audit.json): archive checksums and validation counts.
- [Evidence status](missing_information.md): verified benchmark/calibration records, recorded Kaggle environment and reported GPU usage.

The author and course are Ben Li, CS 6170, confirmed against the midterm presentation and by the author. The report uses the final judge-based results in `../results/`, including corrected question-cluster RQ3 intervals. The week-6 EM report is treated as a preliminary milestone, and the week-3 synthetic outputs are excluded from empirical findings.

The attached main archive was checked against all 14,400 final score rows for keys, answers, token counts, step counts, termination reasons, EM, and token F1. The 600 pilot trajectories contain 50 questions disjoint from the 400 main questions. Both sample-ID fingerprints were independently recalculated. The original main/pilot uploads remain outside the Git checkout and are identified by name and checksum in the evidence inventory. The completed 20-item calibration batch is tracked in `../annotation/calib/`. The real benchmark is available in `../data/`, with corpus and BM25 index supplied as ZIP archives. The author reports approximately 66 GPU-hours of total usage. The supplied software versions, GPU/driver report and notebook are available in `../run_environment/` and summarized in Appendix B. CUDA 13.0 is labeled as driver-reported compatibility, not a verified PyTorch CUDA build.

To rebuild, activate a Python environment with the repository dependencies, then run:

```bash
bash final_report/build.sh
```

This also requires Pandoc with citeproc, pdfLaTeX, and standard LaTeX packages. It uses the saved result CSV files and performs no model inference. It regenerates the two scientific figures, LaTeX, and PDF. It does not regenerate or modify the empirical result tables.

The bibliography focuses on the established methods used in the implemented study. Broader literature claims and headline numbers from the proposal/midterm are not repeated as independently reproduced results.
