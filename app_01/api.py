from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Assuming the root_agent is defined and ready to import from a separate file
from .agent import root_agent

# --- Pydantic Models for Data Validation and Documentation ---


class QuestionRequest(BaseModel):
    """Defines the expected structure for the incoming request body."""

    question: str


class AnswerResponse(BaseModel):
    """Defines the structure for the outgoing response body."""

    answer: str


# --- Application Setup ---

app = FastAPI(
    title="Agent API",
    description="API to query the intelligent agent.",
    version="1.0.0",
)

# --- Endpoints ---


@app.get("/health", tags=["System"])
def health_check():
    """Returns the status of the API service."""
    return {"status": "ok"}


@app.post(
    "/ask",
    response_model=AnswerResponse,  # Explicitly defines the successful response structure
    tags=["Agent"],
)
async def ask_agent(request_data: QuestionRequest):
    """
    Sends a question to the root agent and returns the generated answer.
    """
    try:
        # FastAPI/Pydantic automatically handled the JSON parsing and validation.
        question = request_data.question

        print("DEBUG: Sending question to agent ->", question)

        # NOTE: If your agent framework supports an async call (e.g., .ainvoke()),
        # it is highly recommended to use it here to improve concurrency.
        # Example: result = await root_agent.ainvoke(question)

        # Using the current synchronous invoke method:
        result = root_agent.run(question)

        # The output structure depends on your agent framework.
        # Assuming it returns an object with an 'output_text' attribute.
        answer_text = getattr(result, "output_text", str(result))

        print("DEBUG: Agent response ->", answer_text)

        # Return the response using the Pydantic AnswerResponse schema
        return {"answer": answer_text}

    except Exception as e:
        # Catch and log any exceptions during agent execution
        print(f"ERROR: An error occurred during agent invocation: {e}")
        # Return a standard HTTP 500 status code with the error detail
        raise HTTPException(status_code=500, detail=f"Internal Agent Error: {e}")
