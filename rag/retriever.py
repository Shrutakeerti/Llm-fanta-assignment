from rag.vectorstore import collection
from rag.embeddings import embed


def retrieve(query):

    results = collection.query(
        query_embeddings=[
            embed([query])[0]
        ],
        n_results=5
    )

    docs = []

    for doc, meta in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):
        docs.append(
            {
                "content":doc,
                "source":meta["source"]
            }
        )

    return docs