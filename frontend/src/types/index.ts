export type Policy = {
  id: number;
  name: string;
  provider: string;
  type: string;
  monthly_premium: number;
  annual_premium: number;
  sum_assured: number;
  policy_term: number;
  risk_category: string;
  coverage_description: string;
};

export type Recommendation = {
  policy_id: number;
  policy_name: string;
  score: number;
  reason: string;
};
