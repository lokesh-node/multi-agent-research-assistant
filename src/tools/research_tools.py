import json
import os
from typing import List, Dict, Any
from langchain_core.tools import tool

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "knowledge_base.json")

def _load_kb() -> List[Dict[str, Any]]:
    """Helper to load documents from the local JSON knowledge base."""
    if not os.path.exists(DATA_PATH):
        return []
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
        return data.get("documents", [])

@tool
def search_knowledge_base(query: str) -> str:
    """
    Retrieves relevant information and document passages from the knowledge base matching the query.
    Use this tool whenever you need facts, technical details, or background information on topics
    such as MCP, LangGraph, ReAct pattern, RAG, Microservices, or Quantum Computing.
    
    Args:
        query: The search terms or question to look up.
        
    Returns:
        Formatted context snippets from matching documents in the knowledge base.
    """
    docs = _load_kb()
    if not docs:
        return "Knowledge base is empty or unavailable."

    query_words = set(query.lower().split())
    scored_docs = []

    for doc in docs:
        searchable_text = f"{doc['title']} {doc['category']} {doc['summary']} {doc['content']} {' '.join(doc.get('tags', []))}".lower()
        score = sum(1 for word in query_words if word in searchable_text)
        if score > 0:
            scored_docs.append((score, doc))

    # Sort documents by relevance score descending
    scored_docs.sort(key=lambda x: x[0], reverse=True)

    if not scored_docs:
        # If no word matches directly, return top 2 general documents as fallback context
        results = docs[:2]
        header = f"No direct keyword match found for '{query}'. Returning top general knowledge base entries:\n"
    else:
        results = [doc for _, doc in scored_docs[:3]]
        header = f"Found {len(results)} relevant entry(ies) for query '{query}':\n"

    formatted_output = [header]
    for idx, doc in enumerate(results, 1):
        formatted_output.append(
            f"--- Document #{idx}: {doc['title']} ({doc['category']}) ---\n"
            f"Summary: {doc['summary']}\n"
            f"Content: {doc['content']}\n"
            f"Tags: {', '.join(doc.get('tags', []))}\n"
        )

    return "\n".join(formatted_output)
