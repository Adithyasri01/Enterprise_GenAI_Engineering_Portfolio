# Enterprise Hybrid RAG

Hybrid lexical/dense retrieval and cross-encoder reranking.

## Dataset
[SciFact](https://github.com/beir-cellar/beir). Raw files are not bundled. Run `Download_Dataset.ipynb` to acquire a private dataset archive. Check source terms before redistribution.

## Run
Open `Enterprise-Hybrid-RAG.ipynb` in Google Colab, select GPU if needed, and Run all. The notebook downloads its own inputs and exports `benchmark_results.csv`.

## Previous baseline evidence
78.03% Recall@10; 58.05% MRR@10. These are user-reported previous-run results, not results of this enhanced notebook. Enhanced performance is unverified.

## Limitations
External downloads and full model execution have not been independently tested. Pretraining contamination is possible. No production-readiness claim.
