# Mufti AI — Semantic search for Quran tafseer

**مفسّر: ابحث في معاني القرآن الكريم وتفسيره بلغتك الطبيعية**

Mufti AI lets you ask a question in natural Arabic and returns the most relevant Quranic verses together with their tafseer (exegesis). Instead of keyword matching, it uses multilingual embeddings and vector search, so a question like "هل مات سيدنا عيسى؟" finds the verses that address it even when they share no exact words with the query.

> **Note:** Mufti AI is a retrieval tool. It does not generate religious rulings or new interpretations; it only returns existing verses and their established tafseer text. Always refer to qualified scholars for fatwa.

## How it works

1. `tafseer.csv` holds each verse (`text`) with its tafseer (`tafseer`).
2. Each tafseer passage is embedded with OpenAI `text-embedding-3-large` and indexed in a **FAISS** vector store (built with LangChain).
3. A query is embedded the same way, and the top-*k* closest passages are returned with their verses.
4. A small **Flask** API serves results, and a lightweight web page (`website/`) provides a search box.

## Project structure

```
main_tafseer.py      # `mofasser` class: build / load the vector store, run searches
python_api.py        # Flask API (GET /fasser, GET /health)
tests.ipynb          # build the index and try example queries
tafseer.csv          # verses + tafseer dataset
FAISS_vector_store/  # prebuilt FAISS index
website/             # simple HTML/JS front end
```

## Quick start

```bash
git clone https://github.com/WalidTorfa/mufti-ai.git
cd mufti-ai
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
python python_api.py          # serves on http://localhost:1234
```

Then open `website/index.html` in your browser and search.

To rebuild the index from `tafseer.csv`, run the cells in `tests.ipynb` (it calls `create_vector_store("FAISS")`).

> The default device is `mps` (Apple Silicon). Change `device` in `python_api.py` if you run elsewhere.

## API

`GET /fasser?text=<question>&k=3`

```json
{
  "اية":   ["...verse 1...", "...verse 2...", "...verse 3..."],
  "تفسير": ["...tafseer 1...", "...tafseer 2...", "...tafseer 3..."]
}
```

`GET /health` → `{"status": "ok"}`

## Roadmap

- Open-source embedding model option (e.g. `intfloat/multilingual-e5-large`) so it runs without an API key
- Surah and ayah references in results
- English query support and additional tafseer sources
- Hosted demo

## Author

**Walid Torfa**, Research Engineer, University of Sharjah · [Google Scholar](https://scholar.google.com/citations?user=qalnGjkAAAAJ)

Contributions and feedback are welcome. Please open an issue or pull request.
