from __future__ import annotations
from dataclasses import dataclass

CHUNK_STRATEGY = {
    "nist": {"chunk_size": 512, "overlap": 64},
    "mitre": {"chunk_size": 384, "overlap": 48},
    "case_evidence": {"chunk_size": 256, "overlap": 32},
    "ir_playbook": {"chunk_size": 768, "overlap": 96},
}


@dataclass
class Chunk:
    text: str
    metadata: dict


def chunk_text(text: str, doctype: str = "case_evidence", source: str = "inline") -> list[Chunk]:
    strategy = CHUNK_STRATEGY.get(doctype, CHUNK_STRATEGY["case_evidence"])
    words = text.split()
    size = strategy["chunk_size"]
    overlap = strategy["overlap"]
    chunks: list[Chunk] = []
    start = 0
    while start < len(words):
        end = min(start + size, len(words))
        chunks.append(Chunk(" ".join(words[start:end]), {"source": source, "doctype": doctype, "start_word": start}))
        if end == len(words):
            break
        start = max(0, end - overlap)
    return chunks
