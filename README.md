# enterprise-knowledge-assistant

A lightweight local Retrieval-Augmented Generation (RAG) project built with FastAPI, FAISS, and sentence-transformers. It lets you upload a `.txt` file, build a vector index, and query for context-grounded answers.

## Project Structure

```text
enterprise-knowledge-assistant/
├── app/
│   ├── main.py
│   ├── rag.py
│   ├── embed.py
│   └── utils.py
├── data/
│   └── sample.txt
├── requirements.txt
└── README.md
```

## Setup

1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

Start the API server:

```bash
uvicorn app.main:app --reload
```

Server URL:

- `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`

## API Usage

### 1. Health Check

`GET /`

Example response:

```json
{"message": "Enterprise Knowledge Assistant API is running."}
```

### 2. Upload and Build Index

`POST /upload`

Upload a `.txt` file (for example `data/sample.txt`) using multipart form data.

PowerShell example:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/upload" -F "file=@data/sample.txt"
```

### 3. Query

`GET /query?q=What is FAISS?`

Example:

```powershell
curl.exe "http://127.0.0.1:8000/query?q=What%20is%20FAISS%3F"
```

Response includes:

- `query`
- `answer`
- `context_used`
