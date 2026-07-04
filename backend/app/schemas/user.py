from pydantic import BaseModel, EmailStr


class UserProfileBase(BaseModel):
    name: str
    email: EmailStr
    age: int
    annual_income: float
    risk_preference: str
    employment_status: str
    dependents: int
    health_status: str
    financial_goals: str


class UserProfileCreate(UserProfileBase):
    pass


class UserProfileUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    annual_income: float | None = None
    risk_preference: str | None = None
    employment_status: str | None = None
    dependents: int | None = None
    health_status: str | None = None
    financial_goals: str | None = None


class UserProfileResponse(UserProfileBase):
    id: int
