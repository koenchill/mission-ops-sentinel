from __future__ import annotations
from app.rag.retriever import HybridRetriever
from app.core.audit_logger import log_tool_call


class RetrievalAgent:
    name = "retrieval"

    def __init__(self):
        self.retriever = HybridRetriever()

    def search_evidence(self, query: str, top_k: int = 3) -> list[dict]:
        results = self.retriever.search(query=query, top_k=top_k)
        log_tool_call(self.name, "search_evidence", {"query": query, "top_k": top_k})
        return results


def register_tools(registry):
    agent = RetrievalAgent()
    registry.register("search_evidence", agent.name, "Search indexed evidence and prior cases", agent.search_evidence)
