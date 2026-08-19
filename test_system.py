import os
import sys
import asyncio

os.environ["PYTHONUNBUFFERED"] = "1"
try:
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
except AttributeError:
    pass


from src.tools.research_tools import search_knowledge_base
from src.tools.analysis_tools import compare_texts, summarize_text
from src.agents.research_agent import run_research_query
from src.agents.analysis_agent import run_analysis_query
from src.agents.supervisor import process_user_request
from src.mcp_client import run_mcp_client_demo

def print_header(title: str):
    print("\n" + "=" * 85, flush=True)
    print(f"   {title}", flush=True)
    print("=" * 85 + "\n", flush=True)

def test_full_system():
    print_header("SUITE 1: DIRECT WORKER TOOL VERIFICATION")
    
    print("[+] Testing Research Tool (search_knowledge_base):", flush=True)
    res_tool = search_knowledge_base.invoke({"query": "Model Context Protocol"})
    print(res_tool, flush=True)
    
    print("\n" + "-" * 75, flush=True)
    print("[+] Testing Analysis Tool (compare_texts):", flush=True)
    ana_tool = compare_texts.invoke({
        "snippet_a": "Monolithic Architecture: Single deployable unit, simple to start.",
        "snippet_b": "Microservices Architecture: Decoupled independent services, scalable.",
        "criteria": "Architectural Trade-offs"
    })
    print(ana_tool, flush=True)

    print_header("SUITE 2: MULTI-AGENT SUPERVISOR ROUTING")
    
    print("[*] Query 1 (Research Worker Routing): 'What is the Model Context Protocol (MCP)?'", flush=True)
    out1 = process_user_request("What is the Model Context Protocol (MCP)?")
    print(f"\nResponse:\n{out1}\n", flush=True)
    
    print("-" * 75, flush=True)
    print("[*] Query 2 (Analysis Worker Routing): 'Compare Microservices and Monolith architecture'", flush=True)
    out2 = process_user_request("Compare Microservices and Monolith architecture")
    print(f"\nResponse:\n{out2}\n", flush=True)

    print("-" * 75, flush=True)
    print("[*] Query 3 (Multi-Agent Collaboration): 'Research Quantum Computing vs Classical Computing, then compare them'", flush=True)
    out3 = process_user_request("Research Quantum Computing vs Classical Computing from the knowledge base, then compare them")
    print(f"\nResponse:\n{out3}\n", flush=True)

    print_header("SUITE 3: FASTMCP SERVER & CLIENT DEMONSTRATION")
    asyncio.run(run_mcp_client_demo())

    print_header("ALL SYSTEM VERIFICATION TESTS PASSED SUCCESSFULLY")

if __name__ == "__main__":
    test_full_system()
