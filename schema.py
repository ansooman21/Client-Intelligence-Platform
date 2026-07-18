from pydantic import BaseModel
from typing import List


class Evidence(BaseModel):
    quote: str
    day: str


class Category(BaseModel):
    status: str
    information_type: str
    summary: str
    evidence: List[Evidence]


class RiskFlag(BaseModel):
    level: str
    issue: str
    reason: str
    information_type: str
    evidence: List[Evidence]


class CoachRecommendation(BaseModel):
    recommendations: List[str]