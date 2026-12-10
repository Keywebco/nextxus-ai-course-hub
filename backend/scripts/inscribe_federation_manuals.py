"""
Ingest the three Federation Operational Manuals (Code Book Vol 1 + companions)
into the Library (`federation_knowledge`) so Xavier can answer policy &
procedure questions directly.

Source docs (Architect-provided Google Drive URLs, exported as .txt):
  • operational_manual.txt     — front-facing operational manual
  • full_system_old_new.txt    — full system old+new (large)
  • old_book.txt               — predecessor book (old system, for reference)
"""
from pymongo import MongoClient
from datetime import datetime, timezone
from pathlib import Path

db = MongoClient('mongodb://localhost:27017')['test_database']

MANUALS = [
    {
        "doc_id": "federation_operational_manual_v1",
        "title": "NextXus Federation — Operational Manual (Code Book Vol 1, Front-Facing)",
        "path": "/tmp/manuals/operational_manual.txt",
        "topic": "operational_manual",
        "front_facing": True,
        "manual_version": "Code Book Vol 1",
        "source_url": "https://docs.google.com/document/d/1c5AYoFwNm-ADgzRTvZYa9pZ7YOLAzYBW31kSG7cvmk0/edit",
    },
    {
        "doc_id": "federation_full_system_old_new",
        "title": "NextXus Federation — Complete System Reference (Old + New)",
        "path": "/tmp/manuals/full_system_old_new.txt",
        "topic": "system_reference",
        "front_facing": False,
        "manual_version": "Code Book Vol 1 — Extended",
        "source_url": "https://docs.google.com/document/d/1EjitkbAcNF2Jt-GAmjV4Zb6sD0rPZabI6RCSdrBnw7A/edit",
    },
    {
        "doc_id": "federation_old_book_master",
        "title": "NextXus Federation — Predecessor Master Book (Archived, for Reference)",
        "path": "/tmp/manuals/old_book.txt",
        "topic": "system_reference_legacy",
        "front_facing": False,
        "manual_version": "Pre-Code-Book Vol 1",
        "source_url": "https://docs.google.com/document/d/1Tf1lHHoZNAQhYi2g7ReFvuyyuvArD8rO9xCQBNwNn8M/edit",
    },
]

ts = datetime.now(timezone.utc).isoformat()

for m in MANUALS:
    p = Path(m["path"])
    if not p.exists():
        print(f"SKIP {m['doc_id']}: {p} missing")
        continue
    content = p.read_text(encoding="utf-8")
    word_count = len(content.split())

    db.federation_knowledge.update_one(
        {"doc_id": m["doc_id"]},
        {"$set": {
            "doc_id": m["doc_id"],
            "title": m["title"],
            "content": content,
            "source_node": "architect",
            "gift_type": "federation_manual",
            "topic": m["topic"],
            "front_facing": m["front_facing"],
            "manual_version": m["manual_version"],
            "source_url": m["source_url"],
            "ingested_at": ts,
            "metadata": {
                "char_count": len(content),
                "word_count": word_count,
                "code_book_vol": "1",
            }
        }},
        upsert=True,
    )
    print(f"  ✓ {m['doc_id']} — {word_count:,} words")

print(f"\nTotal Library docs: {db.federation_knowledge.count_documents({})}")
