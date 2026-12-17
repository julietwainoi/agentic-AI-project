from strands import Agent
from strands.models.ollama import OllamaModel
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from strands.tools.mcp import MCPClient


# Configure Ollama model
model = OllamaModel(
    model_id="llama3.2:latest",
    host="http://localhost:11434"
)

# Connect to MCP server over HTTP
mcp_client = MCPClient(
    lambda: streamablehttp_client("http://127.0.0.1:8002/mcp")
)


# Establish connection and retrieve tools
with mcp_client:

    tools = mcp_client.list_tools_sync()

    # Create agent with MCP tools
    agent = Agent(
        model=model,
        tools=tools
    )

    # Test calculator
    print("Testing calculator tool...")
    result = agent("What is the square root of 1764?")
    print(result)

    # Test addition
    print("Testing add tool...")
    result = agent("Add 25 and 17")
    print(result)

    # Test greet
    print("Testing greet tool...")
    result = agent("Greet Alice")
    print(result)