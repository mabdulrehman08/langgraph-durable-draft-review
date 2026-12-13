from typing import TypedDict

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt


class State(TypedDict, total=False):
    draft: str
    reviewed: str | None


def review(state: State) -> State:
    decision = interrupt({"draft": state["draft"]})
    return {"reviewed": decision["text"]}


def build(checkpointer: SqliteSaver):
    graph = StateGraph(State)
    graph.add_node("review", review)
    graph.add_edge(START, "review")
    graph.add_edge("review", END)
    return graph.compile(checkpointer=checkpointer)

