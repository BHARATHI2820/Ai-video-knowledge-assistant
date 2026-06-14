# AI Video Knowledge Assistant

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about YouTube videos using transcript-based semantic search and Gemini.

## Features

* Extracts transcripts from YouTube videos
* Chunks and processes transcript content
* Generates embeddings using Sentence Transformers
* Stores embeddings in ChromaDB
* Performs semantic similarity search
* Answers questions using Gemini 2.5 Flash
* Interactive Streamlit interface

## Tech Stack

* Python
* Streamlit
* LangChain
* ChromaDB
* Sentence Transformers
* Google Gemini 2.5 Flash
* YouTube Transcript API

## Architecture

YouTube Video URL

↓
Transcript Extraction

↓
Chunking

↓
Embeddings

↓
ChromaDB Vector Store

↓
Semantic Retrieval

↓
Gemini

↓
Answer Generation

## Project Structure

src/

├── youtube_processor.py

├── vector_store.py

├── chatbot.py

app.py

requirements.txt

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Future Improvements

* Multiple video support
* Timestamp citations
* Chat history
* PDF support
* Export conversations
