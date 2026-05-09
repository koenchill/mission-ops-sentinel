from __future__ import annotations
from app.rag.embedder import LocalHashEmbedder

DEFAULT_DOCS = [
    {"id": "nist-au-6", "text": "AU-6 requires audit record review, analysis, and reporting for suspicious activity.", "source": "nist"},
    {"id": "nist-ca-7", "text": "CA-7 requires continuous monitoring of controls and system state.", "source": "nist"},
    {"id": "mitre-t1078", "text": "T1078 Valid Accounts covers adversary use of legitimate credentials.", "source": "mitre"},
    {"id": "ir-playbook", "text": "Preserve logs, scope impact, contain affected identity, and escalate high severity events.", "source": "playbook"},
]


class HybridRetriever:
    def __init__(self, docs: list[dict] | None = None):
        self.docs = docs or DEFAULT_DOCS
        self.embedder = LocalHashEmbedder()

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        query_terms = set(query.lower().split())
        scored = []
        for doc in self.docs:
            doc_terms = set(doc["text"].lower().split())
            keyword_score = len(query_terms & doc_terms)
            vector_score = sum(a * b for a, b in zip(self.embedder.embed(query), self.embedder.embed(doc["text"])))
            score = keyword_score + vector_score
            scored.append({**doc, "score": round(score, 4)})
        return sorted(scored, key=lambda row: row["score"], reverse=True)[:top_k]
