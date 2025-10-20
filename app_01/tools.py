import os
import pandas as pd
from typing import Dict, Any

# Define the path to your Excel file (place this file in your agent's directory)
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
EXCEL_FILE_PATH = os.path.join(BASE_PATH, "redflag_activities_structured.xlsx")


# EXCEL_FILE_PATH = "./redflag_activities_structured.xlsx"


def query_excel_data(query: str) -> Dict[str, Any]:
    """
    Searches the developer-provided Excel data for information matching the user's query.

    The LLM will call this tool when the user's question relates to the Excel file's data.

    Args:
        query: The specific question or request for data from the file.

    Returns:
        A dictionary containing the data found or a message if the data is not available.
    """
    try:
        # 1. Load the data (you would normally do this once during agent initialization)
        df = pd.read_excel(EXCEL_FILE_PATH)

        # 2. Simplistic Data Retrieval Logic:
        # For a real-world scenario, you would use a more complex RAG technique here:
        # e.g., using a vector store (like Vector Search) or a library like LlamaIndex
        # to convert the user's 'query' into a database or DataFrame query.

        # Example logic: Convert the DataFrame to a string for the LLM to process
        # This works best if your Excel file is small.
        data_summary = df.to_markdown(index=False, numalign="left", stralign="left")

        # For a simple approach, pass a structured data snippet back to the LLM
        return {
            "status": "success",
            "data_retrieved": True,
            "data_snippet": f"The entire data set is:\n{data_summary}",
            "instruction_to_llm": "Use the provided data snippet to answer the user's query in a helpful, conversational manner.",
        }
    except FileNotFoundError:
        return {
            "status": "error",
            "data_retrieved": False,
            "message": f"Error: The data file {EXCEL_FILE_PATH} could not be found.",
        }
    except Exception as e:
        return {
            "status": "error",
            "data_retrieved": False,
            "message": f"An error occurred while reading data: {e}",
        }
