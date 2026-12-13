# Durable draft review with LangGraph

A small [LangGraph](https://github.com/langchain-ai/langgraph) example for an editorial review that may outlive the process that started it. The graph pauses before saving a review decision. Its SQLite checkpoint lets a new graph instance recover the original draft by thread ID and resume with an edit or a rejection.

## Run the example

Requires Python 3.11 or newer. In a fresh virtual environment:

    python -m pip install -r requirements.txt
    python -m unittest -v

The integration test starts two reviews, checks that both stop before a decision, closes SQLite, and opens a fresh connection with a rebuilt graph. One thread resumes with edited text and the other with a rejection. Each recovers its own draft and reaches the end of the graph. All inputs are synthetic and execution requires no API credentials.

## Adapt it

Build the graph with a SQLite saver pointing at a persistent file. Invoke it with a draft and a unique configurable thread_id. Present the interrupt payload to the reviewer, then resume the same thread with Command(resume={"text": edited_text}). Use a null text value for rejection. The completed state records the review result locally.
