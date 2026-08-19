import sys
import os
import asyncio

# Ensure stdout/stderr is unbuffered and utf-8 encoded
os.environ["PYTHONUNBUFFERED"] = "1"
try:
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
except AttributeError:
    pass


from src.config import get_llm
from src.agents.supervisor import process_user_request
from src.mcp_client import run_mcp_client_demo

def print_banner(title: str):
    print("\n" + "=" * 80, flush=True)
    print(f"   {title}", flush=True)
    print("=" * 80, flush=True)
    sys.stdout.flush()

def run_test_suite():
    print_banner("MULTI-AGENT RESEARCH ASSISTANT & MCP SYSTEM TEST SUITE")
    
    # Initialize LLM
    try:
        llm = get_llm()
        llm_type = type(llm).__name__
        print(f" LLM Initialized: {llm_type}", flush=True)
    except Exception as e:
        print(f" Warning: Error initializing LLM: {e}. Defaulting to configuration.", flush=True)
        llm = None

    # Test Case 1: Research Worker Routing
    print_banner("TEST CASE 1: Single-Worker Routing -> Research Agent")
    q1 = "What is the Model Context Protocol (MCP) and what core capabilities does it define?"
    print(f"User Query: '{q1}'\n", flush=True)
    response1 = process_user_request(q1, llm)
    print(f"\nResponse:\n{response1}", flush=True)

    # Test Case 2: Analysis Worker Routing
    print_banner("TEST CASE 2: Single-Worker Routing -> Analysis Agent")
    q2 = "Compare Monolithic Architecture and Microservices Architecture, highlighting trade-offs and recommendations."
    print(f"User Query: '{q2}'\n", flush=True)
    response2 = process_user_request(q2, llm)
    print(f"\nResponse:\n{response2}", flush=True)

    # Test Case 3: Multi-Agent Collaboration (Research + Analysis)
    print_banner("TEST CASE 3: Multi-Worker Collaboration -> Research Agent + Analysis Agent")
    q3 = "Research Quantum Computing vs Classical Computing from the knowledge base, then perform a structured comparative analysis of their core differences and trade-offs."
    print(f"User Query: '{q3}'\n", flush=True)
    response3 = process_user_request(q3, llm)
    print(f"\nResponse:\n{response3}", flush=True)

    # Test Case 4: FastMCP Client & Server Demonstration
    print_banner("TEST CASE 4: FastMCP Server & Client Demonstration")
    asyncio.run(run_mcp_client_demo())

    print_banner("ALL TEST CASES EXECUTED SUCCESSFULLY")

if __name__ == "__main__":
    run_test_suite()
