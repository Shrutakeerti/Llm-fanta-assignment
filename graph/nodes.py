from llm.groq_client import invoke
from rag.retriever import retrieve


def query_analysis(state):

    question = state["question"]

    prompt = f"""
Rewrite the following technical question for better semantic retrieval.

Question:
{question}

Return only the rewritten query.
"""

    rewritten_query = invoke(prompt)

    return {
        "rewritten_query": rewritten_query
    }


def retrieval(state):

    query = state["rewritten_query"]

    docs = retrieve(query)

    return {
        "retrieved_docs": docs
    }


def document_grading(state):

    question = state["question"]

    relevant_docs = []

    for doc in state["retrieved_docs"]:

        prompt = f"""
You are a document relevance grader.

Question:
{question}

Document:
{doc['content']}

Answer ONLY one word:

relevant

or

irrelevant
"""

        result = invoke(prompt)

        result = result.strip().lower()

        print("\nDOCUMENT:", doc["source"])
        print("GRADE:", result)

        if result == "relevant":
            relevant_docs.append(doc)

    return {
        "relevant_docs": relevant_docs
    }


def generate(state):

    docs = state["relevant_docs"]

    context = "\n\n".join(
        [doc["content"] for doc in docs]
    )

    sources = list(
        set(
            [doc["source"] for doc in docs]
        )
    )

    prompt = f"""
Answer the user's question using ONLY the provided context.

Question:
{state['question']}

Context:
{context}

Provide a concise and accurate answer.
"""

    answer = invoke(prompt)

    citation_block = "\n".join(
        [f"- {source}" for source in sources]
    )

    final_answer = f"""
{answer}

Sources:
{citation_block}
"""

    return {
        "answer": final_answer
    }