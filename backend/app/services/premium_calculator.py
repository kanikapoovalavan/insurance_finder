def calculate_premium(coverage_amount: float, policy_term: int, user_age: int, risk_factor: float = 1.0):
    base_rate = 0.045
    age_loading = 1 + max(user_age - 30, 0) * 0.01
    term_discount = 1 - min(policy_term, 30) * 0.003

    annual_premium = coverage_amount * base_rate * age_loading * term_discount * risk_factor
    monthly_premium = annual_premium / 12
    maturity_growth = 1 + policy_term * 0.05
    estimated_maturity_benefit = coverage_amount * maturity_growth

    return {
        "monthly_premium": round(monthly_premium, 2),
        "annual_premium": round(annual_premium, 2),
        "estimated_maturity_benefit": round(estimated_maturity_benefit, 2),
    }
