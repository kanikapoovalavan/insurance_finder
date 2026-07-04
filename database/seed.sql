INSERT INTO policies (name, provider, type, monthly_premium, annual_premium, sum_assured, policy_term, risk_category, coverage_description)
VALUES
('Family Shield Plus', 'SecureLife', 'Term', 2200, 26400, 2500000, 25, 'low', 'Comprehensive life coverage for family protection'),
('Growth Protect ULIP', 'FutureInsure', 'ULIP', 4500, 54000, 1500000, 20, 'high', 'Market-linked plan with life cover and wealth growth'),
('Balanced Income Guard', 'TrustCare', 'Endowment', 3000, 36000, 1800000, 22, 'medium', 'Balanced savings with insurance protection');

INSERT INTO policy_benefits (policy_id, benefit) VALUES
(1, 'High sum assured at affordable premium'),
(1, 'Tax benefit under applicable rules'),
(2, 'Potential market-linked growth'),
(3, 'Guaranteed maturity component');

INSERT INTO policy_exclusions (policy_id, exclusion) VALUES
(1, 'Suicide exclusion in first year'),
(2, 'Fund performance risk borne by policyholder'),
(3, 'Claims rejected for non-disclosure of pre-existing conditions');
