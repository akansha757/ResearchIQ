
from pydantic import BaseModel, Field


class ResearchRequest(BaseModel):
    topic: str = Field(
        min_length=3,
        max_length=500,
        description="Topic to research"
    )


class NewsArticle(BaseModel):
    title: str
    link: str
    published: str
    source: str


class ResearchResponse(BaseModel):
    topic: str
    summary: str
    key_points: list[str]
    conclusion: str
    sources: list[NewsArticle]
