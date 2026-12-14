# Final report evidence status

The previously requested benchmark and calibration records are now available. No additional experimental inputs are required for the report's current scope.

- **Benchmark:** the repository contains the real question files and manifest. `data/corpus.zip` contains `corpus.jsonl`; `data/bm25.zip` contains `bm25.pkl`. ZIP integrity, 66,581 corpus records, question fingerprints, sample disjointness, gold-document coverage, and exclusion of conflicting questions have been checked.
- **Score verification:** the 14,400 main-run score rows reproduce against the real evaluation questions and archived judge outputs for outcome, grounding, evidence-recall, composite, cost, and judge-derived fields.
- **Calibration:** the completed 20-trajectory batch is preserved in `annotation/calib/`. It has 73 step labels, all 20 holistic ratings, and no overlap with the main human sample. It is excluded from the main RQ3 correlations.
- **GPU usage:** approximately **66 GPU-hours**, reported by the author as aggregate actual usage. The report distinguishes this estimate from the earlier approximately 78 GPU-hour projection.
- **Recorded environment:** `run_environment/versions.txt`, `gpu.txt`, and `project.ipynb` are available. The paper records Python 3.13.16, vLLM 0.34.0, PyTorch 2.14.0, Transformers 5.20.2, the remaining package versions, two Tesla T4 GPUs (15,360 MiB each), NVIDIA driver 580.178.04, and driver-reported CUDA compatibility 13.0. It distinguishes that CUDA field from the PyTorch CUDA build and installed toolkit. Human annotation duration remains unrecorded, so no measured timing claim is made.

The previously documented missing judge scores and single-annotator limitations remain limitations of the empirical analysis, rather than missing files needed to write the report.
