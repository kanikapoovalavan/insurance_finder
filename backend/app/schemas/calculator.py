from pydantic import BaseModel


class PremiumCalculationRequest(BaseModel):
    coverage_amount: float
    policy_term: int
    user_age: int
    risk_factor: float = 1.0


class PremiumCalculationResponse(BaseModel):
    monthly_premium: float
    annual_premium: float
    estimated_maturity_benefit: float
