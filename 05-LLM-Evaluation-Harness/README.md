# LLM Evaluation Harness

Pretrained model candidate likelihood ranking; not free-form truthfulness.

## Dataset
[TruthfulQA](https://github.com/sylinrl/TruthfulQA). Raw files are not bundled. Run `Download_Dataset.ipynb` to acquire a private dataset archive. Check source terms before redistribution.

## Run
Open `LLM-Evaluation-Harness.ipynb` in Google Colab, select GPU if needed, and Run all. The notebook downloads its own inputs and exports `benchmark_results.csv`.

## Previous baseline evidence
49.75% candidate accuracy. These are user-reported previous-run results, not results of this enhanced notebook. Enhanced performance is unverified.

## Limitations
External downloads and full model execution have not been independently tested. Pretraining contamination is possible. No production-readiness claim.
