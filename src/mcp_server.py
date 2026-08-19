import os
import json
from fastmcp import FastMCP

# Create FastMCP server instance
mcp = FastMCP(
    "ResearchAssistantMCPServer",
    instructions="A FastMCP server providing research assistant tools including weather, news, and knowledge lookups."
)

@mcp.tool()
def get_weather(city: str) -> str:
    """
    Retrieves current weather forecast and environmental conditions for a specified city.
    
    Args:
        city: Name of the city (e.g. 'San Francisco', 'London', 'Tokyo', 'New York').
    """
    city_normalized = city.strip().lower()
    
    mock_weather_db = {
        "san francisco": {"temp": "18C", "condition": "Partly Cloudy", "humidity": "72%", "wind": "14 km/h WSW"},
        "london": {"temp": "14C", "condition": "Light Rain", "humidity": "85%", "wind": "18 km/h SSW"},
        "tokyo": {"temp": "26C", "condition": "Clear Sky", "humidity": "55%", "wind": "8 km/h E"},
        "new york": {"temp": "22C", "condition": "Sunny", "humidity": "60%", "wind": "12 km/h NE"},
        "bengaluru": {"temp": "24C", "condition": "Pleasant", "humidity": "68%", "wind": "10 km/h W"}
    }
    
    info = mock_weather_db.get(
        city_normalized,
        {"temp": "21C", "condition": "Clear", "humidity": "65%", "wind": "11 km/h"}
    )
    
    return (
        f"[Weather Report for {city.title()}]\n"
        f"- Temperature: {info['temp']}\n"
        f"- Condition: {info['condition']}\n"
        f"- Humidity: {info['humidity']}\n"
        f"- Wind: {info['wind']}"
    )

@mcp.tool()
def get_news(topic: str) -> str:
    """
    Retrieves latest news headlines, summaries, and key updates on a given topic.
    
    Args:
        topic: The search topic or keyword (e.g., 'AI', 'Technology', 'Climate', 'Economy').
    """
    topic_normalized = topic.strip().lower()
    
    news_database = {
        "ai": [
            {"title": "Open Standard MCP Gains Widespread Adoption Across Agent Ecosystems", "source": "TechCrunch", "time": "2 hours ago"},
            {"title": "LangGraph Releases New State Graph Features for Autonomous Agents", "source": "VentureBeat", "time": "5 hours ago"}
        ],
        "technology": [
            {"title": "Quantum Computing Breakthrough Achieved in Error Correction", "source": "Wired", "time": "1 day ago"},
            {"title": "Next-Gen Microservices Frameworks Focus on Serverless Simplicity", "source": "InfoQ", "time": "2 days ago"}
        ],
        "economy": [
            {"title": "Global Tech Investments Shift Towards Agentic AI Workflows", "source": "Bloomberg", "time": "3 hours ago"}
        ]
    }
    
    matched_articles = news_database.get(topic_normalized, [
        {"title": f"Latest Developments and Strategic Insights in {topic.title()}", "source": "Global Tech News", "time": "Just now"},
        {"title": f"Industry Analysis: Key Trends Shaping the Future of {topic.title()}", "source": "Market Watch", "time": "4 hours ago"}
    ])
    
    output = [f"[Headline News for '{topic.title()}']\n"]
    for idx, article in enumerate(matched_articles, 1):
        output.append(f"{idx}. **{article['title']}**")
        output.append(f"   Source: {article['source']} | Published: {article['time']}\n")
        
    return "\n".join(output)

@mcp.tool()
def get_knowledge_entry(topic: str) -> str:
    """
    Direct FastMCP tool to query the research assistant knowledge base.
    
    Args:
        topic: Concept or technical subject to query.
    """
    kb_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "knowledge_base.json")
    if os.path.exists(kb_path):
        with open(kb_path, "r", encoding="utf-8") as f:
            kb_data = json.load(f)
            docs = kb_data.get("documents", [])
            matches = [d for d in docs if topic.lower() in d["title"].lower() or topic.lower() in d["content"].lower()]
            if matches:
                doc = matches[0]
                return f"[Knowledge Entry: {doc['title']}]\nSummary: {doc['summary']}\n\nContent:\n{doc['content']}"
                
    return f"No specific entry found for '{topic}' in FastMCP knowledge base."

if __name__ == "__main__":
    print("Starting FastMCP Server 'ResearchAssistantMCPServer'...")
    mcp.run()
