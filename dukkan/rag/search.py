"""Lab 2a: search the policy chunks in Qdrant.

search_policies is an ADK tool: the agent calls it with the customer's
question and language, and answers only from what it returns.
"""
from __future__ import annotations

from qdrant_client import models

from dukkan import config
from dukkan.rag.embeddings import get_embedder
from dukkan.rag.store import get_client

# The Lab 1b extractor labels a message's language as english, arabic,
# egyptian, franco or mixed. The policy files exist in "en" and "ar".
LANGUAGE_TO_DOC = {
    "en": "en", "english": "en",
    "ar": "ar", "arabic": "ar", "egyptian": "ar",
    # Franco-Arabic and mixed messages: search both languages.
    "franco": None, "mixed": None,
}


def doc_language(language: str) -> str | None:
    """'egyptian' -> 'ar', 'english' -> 'en', 'franco' -> None (search both)."""
    return LANGUAGE_TO_DOC.get((language or "").strip().lower())


def search_policies(query: str, language: str) -> dict:
    """Search Dukkan's returns, shipping and warranty policies.

    Use this for every question about returns, refunds, exchanges, shipping
    fees, delivery times or warranty. Answer only from the results.

    query: the customer's question, in their own words.
    language: the customer's language: english, arabic, egyptian, franco or mixed.

    Returns up to 5 results, each with the policy text, the file ("doc") and
    the section, for example doc "returns.en.md" and section "§2.1". Cite every
    answer as [doc section], e.g. [returns.en.md §2.1]. If "results" is empty,
    the policies don't cover the question: say so, and offer a ticket.
    """
    # 1. Turn the customer's language into the policy language ("en", "ar", or None).
    lang = doc_language(language)

    # 2. Build a Qdrant filter on "language" if lang is specified.
    query_filter = (
        models.Filter(
            must=[
                models.FieldCondition(
                    key="language",
                    match=models.MatchValue(value=lang),
                )
            ]
        )
        if lang is not None
        else None
    )

    # 3. Embed the query and search Qdrant inside try/except.
    try:
        query_vector = get_embedder().embed_query(query)
        hits = get_client().query_points(
            collection_name=config.QDRANT_COLLECTION,
            query=query_vector,
            query_filter=query_filter,
            limit=config.RAG_TOP_K,
            with_payload=True,
        ).points
    except Exception as exc:
        return {"error": f"Policy search failed: {exc}"}

    # 4. Return empty results if there are no hits or top score is below threshold.
    if not hits or hits[0].score < config.RAG_SCORE_THRESHOLD:
        return {"results": [], "note": "no relevant policy found"}

    # 5. Return matching results above the score threshold.
    results = [
        {
            "text": (h.payload or {}).get("text", ""),
            "doc": (h.payload or {}).get("doc", ""),
            "section": (h.payload or {}).get("section", ""),
            "score": h.score,
        }
        for h in hits
        if h.score >= config.RAG_SCORE_THRESHOLD
    ]
    return {"results": results}