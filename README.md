# pep-rag-portfolio-r2

# PEP RAG Portfolio

A small retrieval augmented generation app over five public Python Enhancement Proposals: PEP 8, 20, 257, 484, and 572.

## What it does

- Downloads the PEPs from `peps.python.org` into `data/corpus/`
- Builds a TF-IDF retrieval index
- Exposes a FastAPI `/ask` endpoint
- Provides a Streamlit UI
- Ships an offline extractive mode when no LLM key is set
- Includes two evaluation sets:
  - `headline`: the original 51-question benchmark used in the interview demo
  - `strict`: a harder 51-question sanity check with span-level EM/F1
- Includes pytest coverage

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
python scripts/download_peps.py
python scripts/build_index.py
python scripts/build_eval_set.py
pytest
python scripts/evaluate.py
```

## Run the app

Start the API:

```bash
uvicorn app.main:app --reload
```

Start Streamlit in another terminal:

```bash
streamlit run app/streamlit_app.py
```

## LLM mode

If `OPENAI_API_KEY` is set in the environment or `.env`, `/ask` uses the chat completions endpoint. If no key is present, the app automatically falls back to extractive mode.

Optional environment variables:

- `OPENAI_API_KEY`
- `OPENAI_BASE_URL`
- `LLM_MODEL`
- `BACKEND_URL`

## Data provenance

The downloader stores a manifest in `data/manifest.json` with the source URL for each PEP file.
