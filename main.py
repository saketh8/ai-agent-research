import os
import json
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from openai import AzureOpenAI
from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent,AgentExecutor
from tools import search_tool,wiki_tool,save_tool
load_dotenv()

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]
    
llm = AzureChatOpenAI(
    deployment_name=os.getenv("AZURE_OPEN_AI_DEPLOYMENT"), 
    openai_api_version=os.getenv("AZURE_OPEN_AI_API_VERSION", "2024-02-01"),
    azure_endpoint=os.getenv("AZURE_OPEN_AI_ENDPOINT"),    
    api_key=os.getenv("AZURE_OPEN_AI_API_KEY")
)

parser = PydanticOutputParser(pydantic_object=ResearchResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

tools = [search_tool, wiki_tool, save_tool]
agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools
)

agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
query = input("What can i help you research? ")
raw_response = agent_executor.invoke({"query": query})

try:
    output_str = raw_response.get("output")

    # Make sure it's a string before parsing
    if not isinstance(output_str, str):
        raise ValueError("Expected string in 'output', got:", type(output_str))

    structured_response = parser.parse(output_str)  # Let parser do the JSON loading and validation
    print("✅ Structured Response:")
    print(structured_response)
except Exception as e:
    print("Error parsing response", e, "Raw Response - ", raw_response)