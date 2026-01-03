# 🏛️ Stoic-RAG — A Quote-Faithful Stoic Philosophy Assistant

Stoic-RAG is a **Retrieval-Augmented Generation (RAG)** system built on *primary Stoic texts* —  
**Marcus Aurelius’ _Meditations_** and **Seneca’s _Letters from a Stoic_**.

Unlike generic chatbots, Stoic-RAG:
- Grounds every response in retrieved passages
- Quotes texts **verbatim**
- Provides **precise citations** (Book / Meditation / Letter)
- Speaks in the tone of a **Stoic teacher**, not an AI assistant
- Is **LLM-agnostic** (Groq, OpenAI, or others can be plugged in)

This project is designed for **philosophical accuracy**, not vibes.

---

## ✨ Features

- 📚 **Single Vector Store with Metadata Filters**
- ✂️ **Structure-Aware Chunking**
- 🧠 **Quote-Rich Responses**
- 🔗 **Inline Source Mapping**
- 🧩 **LLM-Agnostic Design**
- 💬 **Follow-up Ready Architecture**

---

## 🗂️ Project Structure

```
Stoic-RAG/
├── data/
├── src/
├── main.py
├── .env
├── requirements.txt
└── README.md
```

---

## 🚀 Setup & Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/stoic-rag.git
cd stoic-rag
```

### 2️⃣ Create and activate a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Configuration

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

---

## 📥 Data Preparation

1. Place raw texts in `data/raw/`
2. Run chunking:
   ```bash
   python src/ingestion/chunk_text.py
   ```
3. Ingest into Chroma:
   ```bash
   python src/ingestion/ingest_chroma.py
   ```

---

## 🧠 Running the Assistant

```bash
python main.py
```

Ask Stoic questions and receive grounded, cited answers.

---
