from pydantic import BaseModel
from typing import Optional


class QueryRequest(BaseModel):

    question: str


class QueryResponse(BaseModel):

    answer: str


class FeedbackRequest(BaseModel):

    question: str

    answer: str

    rating: str

    comment: Optional[str] = ""