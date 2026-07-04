from pydantic import BaseModel, ConfigDict, Field


class RecommendationRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    user_id: int = Field(alias="userId")


class RecommendationItem(BaseModel):
    policy_id: int
    policy_name: str
    score: float
    reason: str


class RecommendationResponse(BaseModel):
    items: list[RecommendationItem]
