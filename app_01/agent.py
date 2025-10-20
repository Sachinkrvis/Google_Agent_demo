# from google.adk.agents.llm_agent import Agent

# root_agent = Agent(
#     model="gemini-2.5-flash",
#     name="root_agent",
#     description="A helpful assistant for user questions.",
#     instruction="Answer user questions to the best of your knowledge",
# )

from google.adk.agents import Agent
from .tools import query_excel_data  # Import your custom tool

root_agent = Agent(
    name="excel_data_agent",
    model="gemini-2.5-flash",
    instruction=(
        "You are an assistant who helps users with data from a private Excel file. "
        "*CRITICAL:* If the user's question is about RedFlag, ActivityName, Description, or anything that seems "
        "to require data analysis, *ALWAYS* use the query_excel_data tool first. "
        "If the question is about general knowledge (e.g., history, current events), use your own knowledge base."
    ),
    tools=[query_excel_data],  # The agent now knows how to access your file
)
