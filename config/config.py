
import os
from dataclasses import dataclass
from dotenv import load_dotenv


load_dotenv()


@dataclass
class DBConfig:
    uri: str = os.getenv(
        "SOURCE_DB_URI",
        f"postgresql://postgres:{os.getenv('DB_PASS')}@localhost:5432/{os.getenv('DB')}"
    )
    table: str = os.getenv("SOURCE_DB_TABLE", os.getenv("TABLE"))



@dataclass
class StorageConfig:
    base_dir: str = os.getenv("STORAGE_BASE_DIR", "./")
    bronze_path: str = os.path.join(base_dir, "bronze_documents.jsonl")
    silver_path: str = os.path.join(base_dir, "silver_chunks.jsonl")
    gold_path: str = os.path.join(base_dir, "vector_store")



@dataclass
class GeminiConfig:
    api_key: str = os.getenv("GEMINI_API_KEY", "")
    model: str = os.getenv("GEMINI_EMBED_MODEL", "gemini-embedding-001")


db_config = DBConfig()
storage_config = StorageConfig()
gemini_config = GeminiConfig()
