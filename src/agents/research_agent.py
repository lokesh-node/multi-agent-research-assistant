from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage
from src.config import get_llm
from src.tools.research_tools import search_knowledge_base

RESEARCH_SYSTEM_PROMPT = (
    "You are a specialized Research Agent expert in knowledge discovery and document retrieval. "
    "Your primary responsibility is to find, retrieve, and present accurate factual information "
    "from the internal knowledge base. ALWAYS use the search_knowledge_base tool to gather context "
    "before formulating your answer. Provide clear, well-referenced factual responses based on the retrieved documents."
)

def create_research_agent(llm=None):
    """
    Creates and returns the Research Agent compiled graph using create_react_agent.
    """
    if llm is None:
        llm = get_llm()
    
    agent = create_react_agent(
        model=llm,
        tools=[search_knowledge_base],
        prompt=RESEARCH_SYSTEM_PROMPT
    )
    return agent

def run_research_query(query: str, llm=None) -> str:
    """
    Executes a research query through the Research Agent and returns the final response string.
    """
    agent = create_research_agent(llm)
    result = agent.invoke({"messages": [HumanMessage(content=query)]})
    
    messages = result.get("messages", [])
    if messages:
        return str(messages[-1].content)
    return "No research output returned."
