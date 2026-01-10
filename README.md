# AI-Ready Vector Database 

This project implements a robust data engineering pipeline to prepare movie data for AI-powered semantic search. It demonstrates best practices in data extraction, cleaning, transformation, and storage for downstream machine learning applications.

The pipeline follows a **bronze-silver-gold** architecture, ensuring data quality, traceability, and efficiency.

---

## Workflow

### 1. Data Ingestion (Bronze Layer)
- Connects to a PostgreSQL database containing raw movie records.
- Extracts key fields: title, genre, overview, director, cast, and update timestamps.
- Writes raw data as newline-delimited JSON (`bronze_documents.jsonl`), preserving the original data as the source of truth.

### 2. Data Transformation & Chunking (Silver Layer)
- Reads the bronze JSONL file.
- Cleans and normalizes text fields to remove noise.
- Combines relevant metadata into descriptive text blobs.
- Splits text into smaller, overlapping chunks using a recursive character splitter for optimal embedding.
- Stores chunked data with metadata into a silver JSONL file (`silver_chunks.jsonl`).

### 3. Data Preparation for Embeddings (Gold Layer)
- Loads silver chunks.
- Generates dense vector embeddings using the Google Gemini embedding model.
- Indexes vectors in a FAISS vector store for fast similarity search.
- Saves the vector store locally for downstream retrieval applications.

---

## Project Structure

- **config.py** — Loads environment variables for database credentials, storage paths, and Google API keys.  
- **bronze_ingest.py** — Extracts raw movie data from PostgreSQL and writes the bronze dataset.  
- **silver_transform.py** — Cleans and chunks data into silver format with metadata.  
- **gold_embeddings.py** — Generates embeddings and builds a FAISS vector store for semantic search.  
- **rag_app.py** — Loads FAISS index and runs a retrieval-augmented generation pipeline for querying.  

Intermediate storage files:  
- `bronze_documents.jsonl` — Raw data.  
- `silver_chunks.jsonl` — Cleaned and chunked text data.  
- `vector_store/` — FAISS index of embeddings.

---

## Infrastructure and Automation

- **Terraform** automates repository creation and initial README upload on GitHub.  
- Environment variables are stored in a `.env` file for credentials and API keys.  
- Modular design allows for extension to new datasets, embedding models, or vector stores.  

### Terraform Workflow

1. Set GitHub token:

```bash
export TF_VAR_github_token="your_personal_access_token_here"
