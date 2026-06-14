from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag.vectorstore import collection
from rag.embeddings import embed


DOCS_PATH = "docs"


def ingest():

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    all_chunks = []

    docs_dir = Path(DOCS_PATH)

    if not docs_dir.exists():
        raise Exception(
            f"Documents folder not found: {DOCS_PATH}"
        )

    for file in docs_dir.glob("*"):

        if not file.is_file():
            continue

        print(f"Processing {file.name}")

        with open(
            file,
            "r",
            encoding="utf-8"
        ) as f:

            text = f.read()

        chunks = splitter.split_text(text)

        for idx, chunk in enumerate(chunks):

            all_chunks.append(
                {
                    "id": f"{file.stem}_{idx}",
                    "text": chunk,
                    "source": file.name
                }
            )

    if len(all_chunks) == 0:
        raise Exception(
            "No document chunks found."
        )

    print(
        f"Creating embeddings for {len(all_chunks)} chunks..."
    )

    embeddings = embed(
        [chunk["text"] for chunk in all_chunks]
    )

    collection.add(
        ids=[
            chunk["id"]
            for chunk in all_chunks
        ],
        documents=[
            chunk["text"]
            for chunk in all_chunks
        ],
        metadatas=[
            {
                "source": chunk["source"]
            }
            for chunk in all_chunks
        ],
        embeddings=embeddings
    )

    print(
        f"Successfully indexed {len(all_chunks)} chunks."
    )