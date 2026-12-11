# Intelligent LLM Gateway

Instruction-length routing simulation; no provider calls.

## Dataset
[Stanford Alpaca](https://github.com/tatsu-lab/stanford_alpaca). Raw files are not bundled. Run `Download_Dataset.ipynb` to acquire a private dataset archive. Check source terms before redistribution.

## Run
Open `Intelligent-LLM-Gateway.ipynb` in Google Colab, select GPU if needed, and Run all. The notebook downloads its own inputs and exports `benchmark_results.csv`.

## Previous baseline evidence
52,002 workloads; 51,945 short and 57 long. These are user-reported previous-run results, not results of this enhanced notebook. Enhanced performance is unverified.

## Limitations
External downloads and full model execution have not been independently tested. Pretraining contamination is possible. No production-readiness claim.
