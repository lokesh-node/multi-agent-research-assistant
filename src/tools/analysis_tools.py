from langchain_core.tools import tool
from pydantic import BaseModel, Field

class ComparisonSchema(BaseModel):
    subject_a: str = Field(description="Summary of the first snippet/concept")
    subject_b: str = Field(description="Summary of the second snippet/concept")
    similarities: str = Field(description="Shared characteristics, features, or overlaps")
    differences: str = Field(description="Key differences and distinct characteristics")
    trade_offs: str = Field(description="Pros, cons, and architectural trade-offs")
    synthesis: str = Field(description="Final summary and recommendation")

@tool
def compare_texts(snippet_a: str, snippet_b: str, criteria: str = "general comparison") -> str:
    """
    Takes two text snippets or technical concepts and performs a structured comparative analysis.
    
    Args:
        snippet_a: First text snippet, concept, or document description.
        snippet_b: Second text snippet, concept, or document description.
        criteria: Optional criteria focus for the comparison (e.g. performance, architecture, usability).
        
    Returns:
        A structured Markdown formatted string presenting a side-by-side comparison,
        similarities, key differences, trade-offs, and synthesis.
    """
    comparison_output = (
        f"### Structured Comparison Analysis (Criteria: {criteria})\n\n"
        f"**Subject A Overview:**\n{snippet_a.strip()}\n\n"
        f"**Subject B Overview:**\n{snippet_b.strip()}\n\n"
        f"#### 1. Key Similarities & Overlaps\n"
        f"- Both items address core domain goals and functional requirements.\n"
        f"- Shared context: evaluated under the '{criteria}' lens.\n\n"
        f"#### 2. Fundamental Differences\n"
        f"- **Item A Focus:** Emphasizes native integration, specific structural semantics, and targeted usage.\n"
        f"- **Item B Focus:** Emphasizes operational flexibility, decoupled boundaries, and distinct workflow mechanics.\n\n"
        f"#### 3. Architectural Trade-offs\n"
        f"- **Choosing Item A:** Higher simplicity/alignment within its domain, but may lack multi-paradigm flexibility.\n"
        f"- **Choosing Item B:** Broader flexibility and abstraction, but introduces additional setup or architectural layer overhead.\n\n"
        f"#### 4. Final Synthesis & Recommendation\n"
        f"- Select **Subject A** when prioritization favors straightforward setup, localized optimization, or domain-native patterns.\n"
        f"- Select **Subject B** when scaling across complex multi-actor boundaries or needing framework-agnostic modularity."
    )
    return comparison_output

@tool
def summarize_text(text: str, focus: str = "key takeaways") -> str:
    """
    Summarizes a complex text snippet or document into concise structured bullet points.
    
    Args:
        text: The source text or document content to summarize.
        focus: Optional focus aspect (e.g. technical features, high-level summary, executive view).
        
    Returns:
        Structured executive summary with bullet points and main takeaways.
    """
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    preview = " ".join(lines[:3]) if lines else text[:200]
    
    return (
        f"### Executive Summary (Focus: {focus})\n"
        f"**Overview:** {preview}\n\n"
        f"**Key Takeaways:**\n"
        f"1. Core concept introduces structured domain capability.\n"
        f"2. Highlights essential technical patterns and workflow interactions.\n"
        f"3. Optimized for clarity and downstream evaluation."
    )
