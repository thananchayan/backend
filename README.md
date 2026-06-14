# AI Document QA Bot Backend

A Retrieval-Augmented Generation (RAG) based Question Answering system that allows users to upload PDF documents and ask questions about their content.

The application uses LangChain, ChromaDB, Hugging Face Embeddings, and Google's Gemini model to provide context-aware answers.

---

## Features

- Upload PDF documents
- Split documents into chunks
- Generate vector embeddings
- Store embeddings using ChromaDB
- Semantic similarity search
- Retrieval-Augmented Generation (RAG)
- Answer questions using Gemini 2.5 Flash
- REST API built with FastAPI
- Interactive Swagger documentation

---

## Tech Stack

### Backend
- Python
- FastAPI

### AI Components
- LangChain
- Google Gemini 2.5 Flash
- Hugging Face Embeddings
- ChromaDB

### Document Processing
- PyPDF
- RecursiveCharacterTextSplitter

---

## Project Structure

```text
backend/
│
├── app.py
├── rag.py
├── requirements.txt
├── .env
├── .gitignore
├── Dockerfile
├── README.md
├── uploads/
└── chroma_db/
```

---

## Architecture

```text
PDF Upload
     ↓
PyPDFLoader
     ↓
RecursiveCharacterTextSplitter
     ↓
HuggingFace Embeddings
     ↓
Chroma Vector Database
     ↓
Retriever
     ↓
Gemini 2.5 Flash
     ↓
Answer Generation
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Document-QA-Backend.git

cd AI-Document-QA-Backend
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

Get your API key from:

https://aistudio.google.com

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Home

#### GET /

Response

```json
{
  "message": "AI Document QA Bot"
}
```

---

### Upload PDF

#### POST /upload

Upload a PDF document.

Response

```json
{
  "message": "PDF uploaded successfully"
}
```

---

### Ask Question

#### POST /ask

Request

```json
{
  "question": "What is this document about?"
}
```

Response

```json
{
  "answer": "This document discusses several AI and Machine Learning projects..."
}
```

---

## Example Workflow

### Step 1

Upload a PDF document.

### Step 2

The system:

- Loads the PDF
- Splits text into chunks
- Creates embeddings
- Stores vectors in ChromaDB

### Step 3

Ask questions such as:

- What is this document about?
- Summarize the document.
- What accuracy was achieved in the project?
- Which deep learning model was used?

---

## Dependencies

- FastAPI
- Uvicorn
- LangChain
- LangChain Community
- LangChain Google GenAI
- LangChain HuggingFace
- ChromaDB
- Sentence Transformers
- PyPDF
- Python Dotenv

---

## Future Improvements

- React + Vite frontend
- User authentication
- Multiple PDF support
- Chat history
- Streaming responses
- Docker deployment
- Hugging Face Spaces deployment
- Vercel frontend deployment

---

## Author

**Thavamohan Thananchayan**

- GitHub: https://github.com/thananchayan
- LinkedIn: https://linkedin.com/in/thavamohan-thananchayan

---

## License

This project is licensed under the MIT License.
