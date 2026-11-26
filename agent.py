from agno.agent import Agent
from agno.models.google import GeminiInteractions
from agno.models.openai import OpenAIResponses
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.tools.duckduckgo import DuckDuckGoTools

load_dotenv()

def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        markdown = True,
        tools = [DuckDuckGoTools()],
        instructions = "you are a helpful and Expert travel agent.",
        add_datetime_to_context=True

    )
groq_agent = build_agent()

groq_agent.print_response("My Budget is 1L INR,should i go to Goa or Phuket?")
