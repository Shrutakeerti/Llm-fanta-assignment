from typing import TypedDict, List


class GraphState(TypedDict, total=False):

    question: str

    rewritten_query: str

    retrieved_docs: List

    relevant_docs: List

    answer: str

    retry_count: int