from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent
from src.config import get_llm
from src.agents.research_agent import run_research_query
from src.agents.analysis_agent import run_analysis_query

@tool
def research_worker_tool(query: str) -> str:
    """
    Delegates research, data gathering, and factual document lookup tasks to the Research Agent worker.
    Use this tool whenever you need facts, technical details, or background information from the knowledge base.
    
    Args:
        query: The specific research request or topic to look up.
    """
    print(f"\n[Supervisor Router] -> Delegating query to Research Agent: '{query}'", flush=True)
    return run_research_query(query)

@tool
def analysis_worker_tool(query: str) -> str:
    """
    Delegates structured comparison, evaluation, and summarization tasks to the Analysis Agent worker.
    Use this tool when you need to compare two concepts, analyze differences/similarities, or generate structured takeaways.
    
    Args:
        query: The comparison or analysis query description (include topics or text snippets to compare).
    """
    print(f"\n[Supervisor Router] -> Delegating query to Analysis Agent: '{query}'", flush=True)
    return run_analysis_query(query)



SUPERVISOR_SYSTEM_PROMPT = (
    "You are the Supervisor Agent leading a multi-agent system consisting of two specialist worker tools:\n"
    "1. `research_worker_tool`: Specialist in retrieving facts and documentation from the knowledge base.\n"
    "2. `analysis_worker_tool`: Specialist in comparing concepts, summarizing snippets, and evaluating trade-offs.\n\n"
    "ROUTING INSTRUCTIONS:\n"
    "- If the request requires finding facts or document lookups (e.g., 'What is MCP?'), call `research_worker_tool`.\n"
    "- If the request requires comparing snippets or summarizing provided text (e.g., 'Compare A and B'), call `analysis_worker_tool`.\n"
    "- If the request requires BOTH research and comparison (e.g., 'Research MCP and LangGraph, then compare them'), FIRST call `research_worker_tool` to gather facts, and THEN call `analysis_worker_tool` with the facts to perform the comparison.\n"
    "Always synthesize the final result into a clear, structured response."
)

def create_supervisor_agent(llm=None):
    """
    Creates and returns the Supervisor Agent graph with worker tools attached.
    """
    if llm is None:
        llm = get_llm()
        
    supervisor = create_react_agent(
        model=llm,
        tools=[research_worker_tool, analysis_worker_tool],
        prompt=SUPERVISOR_SYSTEM_PROMPT
    )
    return supervisor

def process_user_request(user_input: str, llm=None) -> str:
    """
    Processes a user request through the Supervisor agent workflow.
    Implements intelligent routing and fallback execution if tool calls are bypassed.
    """
    supervisor = create_supervisor_agent(llm)
    
    # Run the supervisor graph
    result = supervisor.invoke({"messages": [HumanMessage(content=user_input)]})
    messages = result.get("messages", [])
    
    if messages:
        final_content = str(messages[-1].content)
        # Verify if worker tools were called or if we should execute fallback execution
        tool_called = any(getattr(m, "tool_calls", None) for m in messages)
        
        if tool_called or len(messages) > 2:
            return final_content
            
    # Fallback routing logic in case LLM directly responds without tool invocation
    input_lower = user_input.lower()
    if "compare" in input_lower or "difference" in input_lower or "versus" in input_lower or "vs" in input_lower:
        if "research" in input_lower or "find" in input_lower or "what is" in input_lower or "kb" in input_lower or "knowledge" in input_lower:
            # Multi-worker scenario fallback
            res_output = run_research_query(user_input, llm)
            analysis_prompt = f"Based on this research output:\n{res_output}\nPerform a structured comparison and analysis addressing user request: {user_input}"
            ana_output = run_analysis_query(analysis_prompt, llm)
            return f"### [Supervisor Orchestration: Research + Analysis]\n\n**Research Findings:**\n{res_output}\n\n**Comparative Analysis:**\n{ana_output}"
        else:
            # Analysis worker scenario fallback
            ana_output = run_analysis_query(user_input, llm)
            return f"### [Supervisor Delegated to Analysis Worker]\n\n{ana_output}"
    else:
        # Research worker scenario fallback
        res_output = run_research_query(user_input, llm)
        return f"### [Supervisor Delegated to Research Worker]\n\n{res_output}"
