from ..config.config import *
import json
import re
import sqlalchemy as sa


def parse_year(value) -> int:
    if not value:
        return 0
    digits = re.sub(r"\D", "", str(value))
    return int(digits) if digits else 0

def fetch_documents(limit: int = 100_000):
    engine = sa.create_engine(db_config.uri)

    # Use SQLAlchemy text with bind parameter (:limit)
    query = sa.text(f"""
        SELECT movie_id, movie_name, year, genre, overview, director, movie_cast, updated_at
        FROM {db_config.table}
        ORDER BY updated_at ASC
        LIMIT :limit
    """)

    with engine.connect() as conn:
        result = conn.execute(query, {"limit": limit})
        for row in result:
            yield {
                "id": str(row.movie_id),
                "title": row.movie_name or "",
                "year": parse_year(row.year),
                "genre": row.genre or "",
                "overview": row.overview or "",
                "director": row.director or "",
                "cast": row.movie_cast or "",
                "updated_at": row.updated_at.isoformat() if row.updated_at else None,
            }

def write_bronze_jsonl():
    path = storage_config.bronze_path
    with open(path, "w", encoding="utf-8") as f:
        for doc in fetch_documents():
            f.write(json.dumps(doc, ensure_ascii=False) + "\n")
    print(f"Bronze written to {path}")

if __name__ == "__main__":
    write_bronze_jsonl()