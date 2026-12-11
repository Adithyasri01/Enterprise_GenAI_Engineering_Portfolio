# Enterprise GenAI Engineering Portfolio

**Adithya Kumar Sridhar** | Public benchmark experiments in generative AI engineering.

Five research-oriented prototypes with a master Colab notebook and independent project notebooks.

## Projects (in execution order)

| Project | Dataset | Enhanced implementation | Previous measured baseline |
|---|---|---|---|
| [01 Enterprise-Hybrid-RAG](01-Enterprise-Hybrid-RAG/README.md) | SciFact | Hybrid lexical/dense retrieval and cross-encoder reranking | 78.03% Recall@10; 58.05% MRR@10 |
| [02 Intelligent-LLM-Gateway](02-Intelligent-LLM-Gateway/README.md) | Stanford Alpaca | Instruction-length workload routing simulation | 52,002 workloads; 51,945 short / 57 long |
| [03 Secure-Agentic-AI](03-Secure-Agentic-AI/README.md) | Deepset Prompt Injections | Word/character TF-IDF prompt injection classifier | 86.21% accuracy; 86.10% macro F1 |
| [04 Conversational-SQL-Analyst](04-Conversational-SQL-Analyst/README.md) | Spider | Schema-aware Qwen SQL generation | 0% exact match; zero database coverage |
| [05 LLM-Evaluation-Harness](05-LLM-Evaluation-Harness/README.md) | TruthfulQA | Pretrained model conditional answer ranking | 49.75% candidate accuracy |

## Run in Google Colab

1. Open [the master notebook](Enterprise_GenAI_Benchmark_Colab.ipynb) in Colab.
2. Select a GPU runtime and Run all. Internet access and model downloads are required.
3. Inspect each experiment status; blocked runs are not successful evaluations.
4. Export enhanced_benchmark_results.csv and SQL predictions (if generated). Preserve the baseline CSV separately.

Alternatively, open the individual notebooks in numbered order. Each downloads its own inputs.

## Dataset acquisition

Run [Public_Benchmark_Datasets.ipynb](Public_Benchmark_Datasets.ipynb) separately to acquire data. Individual project folders also contain Download_Dataset.ipynb. Raw datasets are not included. Check upstream licences before redistribution; Alpaca is generated instruction data, not human conversations.

## Evidence and limitations

The [baseline CSV](results/baseline_benchmark_results.csv) is the original user-supplied Colab output. Enhanced experiments have not been executed or independently reproduced here. The SQL baseline failed on unseen schemas; schema-conditioned generation is an attempted remedy, not a verified improvement. SQL exact match is not execution accuracy. Retrieval metrics do not measure generated answer quality. Gateway routing is simulated, prompt injection classification is not end-to-end agent security, and candidate ranking is not free-form truthfulness. Pretraining contamination is possible. Dependencies are unpinned; full runtime compatibility has not been verified. No production deployment is claimed.

## Author

Adithya Kumar Sridhar | [GitHub](https://github.com/adithyaksridhar)
