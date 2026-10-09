# 📚 LearnFlow — AI-Powered Document Q&A System

A RAG (Retrieval-Augmented Generation) system that allows users to upload PDF documents and ask questions in natural language. Built with LangChain, FAISS, Groq LLM, and monitored with LangFuse.

---

## 🏗️ Architecture

```
User Question
      ↓
FastAPI Endpoint (/ask)
      ↓
FAISS Vector Store → Retrieve top-k chunks
      ↓
Prompt Template (context + question)
      ↓
Groq LLM (openai/gpt-oss-120b)
      ↓
Answer + LangFuse Tracing
```

---

## 🛠️ Tech Stack

| Layer              | Technology                             |
| ------------------ | -------------------------------------- |
| **API**            | FastAPI + Uvicorn                      |
| **RAG Framework**  | LangChain (LCEL)                       |
| **Embeddings**     | HuggingFace `all-MiniLM-L6-v2` (local) |
| **Vector Store**   | FAISS                                  |
| **LLM**            | openai/gpt-oss-120b via Groq API             |
| **Observability**  | LangFuse                               |
| **PDF Processing** | PyPDFLoader                            |

---

## ✨ Features

- 📄 Upload any PDF via REST API
- 💬 Ask questions in any language — answers in the same language
- 🔍 Semantic search with FAISS vector store
- 📊 Full pipeline observability with LangFuse (latency, token usage, traces)
- 🚫 Hallucination prevention — LLM only uses document context
- ⚡ Fast local embeddings — no external embedding API needed

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- [uv](https://github.com/astral-sh/uv)
- Groq API key → [console.groq.com](https://console.groq.com)
- LangFuse account → [cloud.langfuse.com](https://cloud.langfuse.com)

### Installation

```bash
# Clone the repo
git clone https://github.com/humeyrapolat/learnflow.git
cd learnflow

# Install dependencies
uv sync

# Set up environment variables
cp .env.example .env
# Fill in your API keys
```

### Run

```bash
uvicorn app.api:app --reload
```

API will be available at `http://localhost:8000`
Swagger docs at `http://localhost:8000/docs`

---

## 📡 API Endpoints

### `POST /upload`

Upload a PDF file to be indexed.

**Request:** `multipart/form-data`

```
file: <your_pdf_file>
```

**Response:**

```json
{
  "message": "PDF başarıyla yüklendi ve işlendi!",
  "filename": "paper.pdf",
  "chunks_info": "RAG chain hazır, soru sorabilirsiniz"
}
```

### `POST /ask`

Ask a question about the uploaded PDF.

**Request:**

```json
{
  "question": "What is the gold standard for reproducibility?"
}
```

**Response:**

```json
{
  "question": "What is the gold standard for reproducibility?",
  "answer": "The gold standard requires the entire analysis to be reproducible with a single command..."
}
```

### `GET /`

Health check.

---

## 📁 Project Structure

```
learnflow/
├── app/
│   ├── __init__.py
│   ├── api.py          # FastAPI endpoints
│   └── rag.py          # RAG pipeline (LangChain LCEL)
├── uploaded_pdfs/      # Uploaded PDFs stored here
├── .env.example        # Environment variables template
├── Dockerfile          # Docker configuration
├── pyproject.toml      # Dependencies
└── README.md
```

---

## 📊 Evaluation

A 31-question set (`eval/questions.py`) covers both sample PDFs in
`uploaded_pdfs/`, across five categories: basic retrieval, multi-chunk
synthesis, out-of-scope/hallucination checks (the system should refuse
rather than guess), phrasing robustness (same question, different wording
or language), and edge cases.

```bash
uv run python eval/run_eval.py
```

Scoring is a documented heuristic — keyword-substring match against each
question's expected keywords, or a refusal-phrase match for the
hallucination-check questions — not an LLM-judged or RAGAS semantic score.
Per-question results and the overall/per-category accuracy are written to
`eval/results.json`.

## 🔭 Observability

Every query is traced in LangFuse:

- Full pipeline trace (retriever → prompt → LLM → parser)
- Token usage per request
- Latency per step
- Input/output at each stage

---

## 🗺️ Roadmap

- [ ] Multi-PDF support
- [ ] Multimodal RAG (images + text)
- [ ] Docker deployment
- [ ] Frontend UI

---

## 💡 Key Technical Decisions

**Why local embeddings?**
HuggingFace `all-MiniLM-L6-v2` runs locally — no API cost, no latency for embedding generation.

**Why LCEL over RetrievalQA?**
LangChain's newer LCEL syntax gives full visibility into each pipeline step, making debugging and optimization easier.

**Why temperature=0?**
This is a document Q&A system — consistency and accuracy matter more than creativity.
