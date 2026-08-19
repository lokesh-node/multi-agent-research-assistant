from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage
from src.config import get_llm
from src.tools.analysis_tools import compare_texts, summarize_text

ANALYSIS_SYSTEM_PROMPT = (
    "You are a specialized Analysis Agent expert in technical analysis, structural comparison, and text synthesis. "
    "Your primary responsibility is to analyze information, evaluate trade-offs, and compare concepts or snippets. "
    "ALWAYS use the compare_texts or summarize_text tools to format and structure your analysis. "
    "Deliver clear, structured comparisons covering similarities, differences, trade-offs, and recommendations."
)

def create_analysis_agent(llm=None):
    """
    Creates and returns the Analysis Agent compiled graph using create_react_agent.
    """
    if llm is None:
        llm = get_llm()
        
    agent = create_react_agent(
        model=llm,
        tools=[compare_texts, summarize_text],
        prompt=ANALYSIS_SYSTEM_PROMPT
    )
    return agent

def run_analysis_query(query: str, llm=None) -> str:
    """
    Executes an analysis query through the Analysis Agent and returns the final response string.
    """
    agent = create_analysis_agent(llm)
    result = agent.invoke({"messages": [HumanMessage(content=query)]})
    
    messages = result.get("messages", [])
    if messages:
        return str(messages[-1].content)
    return "No analysis output returned."
