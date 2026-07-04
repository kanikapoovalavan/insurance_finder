from pydantic import BaseModel


class PolicyBase(BaseModel):
    id: int
    name: str
    provider: str
    type: str
    monthly_premium: float
    annual_premium: float
    sum_assured: float
    policy_term: int
    risk_category: str
    coverage_description: str


class PolicyDetail(PolicyBase):
    benefits: list[str]
    exclusions: list[str]


class PolicyListResponse(BaseModel):
    items: list[PolicyBase]
