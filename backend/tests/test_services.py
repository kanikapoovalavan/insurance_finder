from types import SimpleNamespace

from app.services.premium_calculator import calculate_premium
from app.services.recommendation_engine import recommend_policies


def test_premium_calculation_shape():
    result = calculate_premium(coverage_amount=500000, policy_term=20, user_age=35)
    assert result["monthly_premium"] > 0
    assert result["annual_premium"] > result["monthly_premium"]
    assert result["estimated_maturity_benefit"] > 500000


def test_recommendation_sorted_desc():
    user = SimpleNamespace(age=32, annual_income=1200000, risk_preference="medium", dependents=1)
    p1 = SimpleNamespace(id=1, name="Balanced Shield", annual_premium=60000, risk_category="medium")
    p2 = SimpleNamespace(id=2, name="Growth Plus", annual_premium=180000, risk_category="high")

    ranked = recommend_policies(user, [p2, p1])
    assert ranked[0]["policy_id"] == 1
    assert ranked[0]["score"] >= ranked[1]["score"]
