# Secure Agentic AI

Word and character TF-IDF prompt injection classification; not a deployed agent.

## Dataset
[Deepset Prompt Injections](https://huggingface.co/datasets/deepset/prompt-injections). Raw files are not bundled. Run `Download_Dataset.ipynb` to acquire a private dataset archive. Check source terms before redistribution.

## Run
Open `Secure-Agentic-AI.ipynb` in Google Colab, select GPU if needed, and Run all. The notebook downloads its own inputs and exports `benchmark_results.csv`.

## Previous baseline evidence
86.21% accuracy; 86.10% macro F1. These are user-reported previous-run results, not results of this enhanced notebook. Enhanced performance is unverified.

## Limitations
External downloads and full model execution have not been independently tested. Pretraining contamination is possible. No production-readiness claim.
