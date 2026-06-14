from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

from pathlib import Path
import json

from models.schemas import (
    QueryRequest,
    FeedbackRequest
)

from graph.workflow import graph

from rag.ingest import ingest

router = APIRouter()

DOCS_DIR = Path("docs")

FEEDBACK_FILE = Path(
    "storage/feedback.json"
)


@router.post("/query")
def query(req: QueryRequest):

    result = graph.invoke(
        {
            "question": req.question,
            "retry_count": 0
        }
    )

    return {
        "answer": result.get(
            "answer",
            "No answer found."
        )
    }


@router.post("/ingest")
async def upload_document(
    file: UploadFile = File(...)
):

    DOCS_DIR.mkdir(
        exist_ok=True
    )

    destination = (
        DOCS_DIR / file.filename
    )

    content = await file.read()

    with open(
        destination,
        "wb"
    ) as f:

        f.write(content)

    ingest()

    return {
        "message":
        f"{file.filename} indexed."
    }


@router.get("/documents")
def documents():

    DOCS_DIR.mkdir(
        exist_ok=True
    )

    files = [
        file.name
        for file in DOCS_DIR.glob("*")
    ]

    return {
        "documents": files
    }


@router.post("/feedback")
def feedback(
    req: FeedbackRequest
):

    FEEDBACK_FILE.parent.mkdir(
        exist_ok=True
    )

    if FEEDBACK_FILE.exists():

        data = json.loads(
            FEEDBACK_FILE.read_text()
        )

    else:

        data = []

    data.append(
        req.model_dump()
    )

    FEEDBACK_FILE.write_text(
        json.dumps(
            data,
            indent=2
        )
    )

    return {
        "message":
        "Feedback stored."
    }