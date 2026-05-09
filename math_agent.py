import asyncio
import os

from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent


async def main():
    # 1. Connexion au serveur MCP
    client = MultiServerMCPClient({
        "math": {
            "command": "python",
            "args": ["math_server.py"],
            "transport": "stdio"
        }
    })

    # 2. Récupérer les outils
    tools = await client.get_tools()

    # 3. Afficher les tools
    print(f"Outils découverts ({len(tools)}) : {[t.name for t in tools]}")

    # 4. LLM
    llm = ChatOpenAI(
        model="openai/gpt-oss-120b:free",
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        openai_api_base="https://openrouter.ai/api/v1",
    )

    # 5. Créer l’agent
    agent = create_agent(model=llm, tools=tools)

    # 6. Poser une question
    response = await agent.ainvoke({
        "input": "Calcule (17 + 23) x 4"
    })

    print(response["output"])


if __name__ == "__main__":
    asyncio.run(main())