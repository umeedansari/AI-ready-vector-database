import json
from pathlib import Path
from typing import List, Dict
from langchain_text_splitters import RecursiveCharacterTextSplitter
from ..config.config import *

MAX_CHUNK_TOKENS = 100  # simple length heuristic

def basic_clean_text(text: str) -> str:
    text = text.replace("\n", " ").strip()
    return " ".join(text.split())

def naive_chunk(text: str, max_tokens: int = MAX_CHUNK_TOKENS) -> List[str]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=max_tokens,
        chunk_overlap=25
    )
    return splitter.split_text(text)   # ✅ use split_text for strings

def validate_chunk_record(rec: Dict) -> bool:
    required = ["chunk_id", "doc_id", "chunk_text", "updated_at"]
    return all(k in rec for k in required)

def transform_bronze_to_silver():
    bronze_path = Path(storage_config.bronze_path)
    silver_path = Path(storage_config.silver_path)

    with bronze_path.open("r", encoding="utf-8") as fin, \
         silver_path.open("w", encoding="utf-8") as fout:
        for line in fin:
            doc = json.loads(line)

            # Build full text from movie fields
            full_text = basic_clean_text(
                f"{doc.get('title', doc.get('movie_name', ''))}. "
                f"{doc.get('overview', '')} "
                f"Genre: {doc.get('genre', '')}. "
                f"Director: {doc.get('director', '')}. "
                f"year : {doc.get('year','')}."
                f"Cast: {doc.get('cast', doc.get('movie_cast', ''))}"
            )
            # print(full_text)

            chunks = naive_chunk(full_text)

            for i, chunk in enumerate(chunks):
                rec = {
                    "chunk_id": f"{doc['id']}_{i}",
                    "doc_id": doc["id"],
                    "chunk_index": i,
                    "chunk_text": chunk,
                    "updated_at": doc["updated_at"],
                }
                if not validate_chunk_record(rec):
                    continue
                fout.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"Silver chunks written to {silver_path}")

if __name__ == "__main__":
    transform_bronze_to_silver()