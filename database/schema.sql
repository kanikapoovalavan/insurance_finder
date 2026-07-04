CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    age INTEGER NOT NULL,
    annual_income NUMERIC(12,2) NOT NULL,
    risk_preference VARCHAR(50) NOT NULL,
    employment_status VARCHAR(100) NOT NULL,
    dependents INTEGER DEFAULT 0,
    health_status VARCHAR(100) DEFAULT 'unknown',
    financial_goals TEXT DEFAULT '',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS auth_credentials (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    password_hash VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS policies (
    id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    provider VARCHAR(120) NOT NULL,
    type VARCHAR(80) NOT NULL,
    monthly_premium NUMERIC(12,2) NOT NULL,
    annual_premium NUMERIC(12,2) NOT NULL,
    sum_assured NUMERIC(14,2) NOT NULL,
    policy_term INTEGER NOT NULL,
    risk_category VARCHAR(50) NOT NULL,
    coverage_description TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS policy_benefits (
    id SERIAL PRIMARY KEY,
    policy_id INTEGER NOT NULL REFERENCES policies(id) ON DELETE CASCADE,
    benefit TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS policy_exclusions (
    id SERIAL PRIMARY KEY,
    policy_id INTEGER NOT NULL REFERENCES policies(id) ON DELETE CASCADE,
    exclusion TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS recommendations (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    policy_id INTEGER NOT NULL REFERENCES policies(id) ON DELETE CASCADE,
    score NUMERIC(6,2) NOT NULL,
    reason TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS saved_policies (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    policy_id INTEGER NOT NULL REFERENCES policies(id) ON DELETE CASCADE,
    UNIQUE(user_id, policy_id)
);
