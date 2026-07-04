from app.models.models import Policy, User


def _score_policy(user: User, policy: Policy) -> tuple[float, str]:
    score = 0.0
    reasons: list[str] = []

    if user.risk_preference.lower() == policy.risk_category.lower():
        score += 40
        reasons.append("Risk preference matches policy risk category")

    income_ratio = policy.annual_premium / max(user.annual_income, 1)
    if income_ratio <= 0.1:
        score += 30
        reasons.append("Premium is affordable relative to annual income")
    elif income_ratio <= 0.2:
        score += 15
        reasons.append("Premium is moderately affordable")

    age_fit = 1 - abs(user.age - 35) / 35
    age_points = max(age_fit, 0) * 20
    score += age_points
    reasons.append("Age suitability considered for long-term coverage")

    dependents_boost = min(user.dependents * 2, 10)
    score += dependents_boost
    if user.dependents > 0:
        reasons.append("Higher dependent count increases coverage priority")

    return round(score, 2), "; ".join(reasons)


def recommend_policies(user: User, policies: list[Policy], top_k: int = 5):
    ranked = []
    for policy in policies:
        score, reason = _score_policy(user, policy)
        ranked.append(
            {
                "policy_id": policy.id,
                "policy_name": policy.name,
                "score": score,
                "reason": reason,
            }
        )

    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked[:top_k]
