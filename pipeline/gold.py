# gold_embeddings.py
import json
from typing import List, Dict
import faiss
from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_core.documents import Document
from ..config.config import * 

BATCH_SIZE = 100


def get_gemini_embed():
    return GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        api_key=gemini_config.api_key,
    )



def get_faiss_store() -> FAISS:
    embeddings = get_gemini_embed()

    # Create an empty FAISS store
    vector_store = FAISS(
        embedding_function=embeddings,
        index=faiss.IndexFlatL2(
            len(embeddings.embed_query("temp vectorstore"))
        ),
        docstore=InMemoryDocstore(),
        index_to_docstore_id={},
    )
    return vector_store



def read_silver_chunks() -> List[Dict]:
    chunks = []
    with open(storage_config.silver_path, "r", encoding="utf-8") as f:
        for line in f:
            chunks.append(json.loads(line))
    return chunks



def add_to_faiss(
    vector_store: FAISS,
    records: List[Dict],
):
    documents = []

    for rec in records:
        doc = Document(
            page_content=rec["chunk_text"],
            metadata={
                "chunk_id": rec["chunk_id"],
                "doc_id": rec["doc_id"],
                "chunk_index": rec["chunk_index"],
                "updated_at": rec["updated_at"],
            },
        )
        documents.append(doc)

    # This computes embeddings + adds to FAISS
    vector_store.add_documents(documents)



def run_gold_pipeline():
    vector_store = get_faiss_store()
    all_chunks = read_silver_chunks()

    print(f"Total silver chunks: {len(all_chunks)}")

    for i in range(0, len(all_chunks), BATCH_SIZE):
        batch = all_chunks[i : i + BATCH_SIZE]
        add_to_faiss(vector_store, batch)
        print(f"Added batch {i // BATCH_SIZE + 1}")

    # Optional: persist FAISS to disk
    vector_store.save_local(storage_config.gold_path)

    print("Gold pipeline completed – embeddings indexed in FAISS.")


if __name__ == "__main__":
    run_gold_pipeline()
