# Conversational SQL Analyst

Schema-conditioned Qwen SQL generation; normalized exact match, not execution accuracy.

## Dataset
[Spider](https://huggingface.co/datasets/xlangai/spider). Raw files are not bundled. Run `Download_Dataset.ipynb` to acquire a private dataset archive. Check source terms before redistribution.

## Run
Open `Conversational-SQL-Analyst.ipynb` in Google Colab, select GPU if needed, and Run all. The notebook downloads its own inputs and exports `benchmark_results.csv`.

## Previous baseline evidence
0% exact match in previous retrieval baseline. These are user-reported previous-run results, not results of this enhanced notebook. Enhanced performance is unverified.

## Limitations
External downloads and full model execution have not been independently tested. Pretraining contamination is possible. No production-readiness claim.
