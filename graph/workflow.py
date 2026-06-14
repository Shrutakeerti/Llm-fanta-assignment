from langgraph.graph import StateGraph
from langgraph.graph import END

from graph.state import GraphState

from graph.nodes import (
    query_analysis,
    retrieval,
    document_grading,
    generate
)

builder = StateGraph(GraphState)

builder.add_node(
    "query_analysis",
    query_analysis
)

builder.add_node(
    "retrieval",
    retrieval
)

builder.add_node(
    "grading",
    document_grading
)

builder.add_node(
    "generation",
    generate
)

builder.set_entry_point(
    "query_analysis"
)

builder.add_edge(
    "query_analysis",
    "retrieval"
)

builder.add_edge(
    "retrieval",
    "grading"
)


def route(state):

    docs = state.get(
        "relevant_docs",
        []
    )

    retries = state.get(
        "retry_count",
        0
    )

    if len(docs) > 0:
        return "generate"

    if retries < 2:

        state["retry_count"] = retries + 1

        print(
            f"Retrying retrieval... Attempt {state['retry_count']}"
        )

        return "retry"

    return "end"


builder.add_conditional_edges(
    "grading",
    route,
    {
        "generate": "generation",
        "retry": "query_analysis",
        "end": END
    }
)

builder.add_edge(
    "generation",
    END
)

graph = builder.compile()