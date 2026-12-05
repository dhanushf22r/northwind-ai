# Week 2.5 practice scripts: "Stop paying per ticket"

Small practice scripts for the fine-tuning chapter in Confluence (📚 Study Material → Week 2.5).
They teach the ideas; they are not the mission. The mission lives in `ft-triage/`.

| File | Teaches | Needs |
| --- | --- | --- |
| `00a_dicts.py` | A ticket is a dictionary | nothing |
| `00b_jsonl.py` | JSONL files: one example per line | nothing |
| `00c_loop_score.py` | Looping two lists and counting matches | nothing |
| `01_tokens.py` | Text → tokens | `pip install transformers` |
| `02_chat_format.py` | One ticket → one chat-format training example | nothing |
| `03_split.py` | Train/test split with a seed + leakage check | nothing |
| `04_baseline.py` | "Before" score from the untuned model in Ollama | Ollama + `ollama pull qwen2.5:1.5b` |
| `05_accuracy.py` | Accuracy per field + valid-JSON rate | nothing |
| `06_confusion.py` | Confusion matrix: which categories get mixed up | nothing |

How to use each one: read it, **write your prediction down**, run it, compare, then do the
"CHANGE ONE THING" at the bottom. Paste the output to Claude if it surprises you.

```bash
cd ~/Desktop/northwind-ai && source .venv/bin/activate
python study/w02-5/00a_dicts.py
```

The category names here are examples. In the mission, use the categories your own generator produces.
