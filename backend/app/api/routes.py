import hashlib
import hmac
import secrets

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, joinedload

from app.db.session import get_db
from app.models.models import AuthCredential, Policy, Recommendation, SavedPolicy, User
from app.schemas.auth import AuthResponse, LoginRequest, SignUpRequest
from app.schemas.calculator import PremiumCalculationRequest, PremiumCalculationResponse
from app.schemas.policy import PolicyBase, PolicyDetail, PolicyListResponse
from app.schemas.recommendation import RecommendationResponse
from app.schemas.user import UserProfileCreate, UserProfileResponse, UserProfileUpdate
from app.services.premium_calculator import calculate_premium
from app.services.recommendation_engine import recommend_policies

router = APIRouter(prefix="/api", tags=["Insurance"])


def _hash_password(password: str, salt: str | None = None) -> str:
    effective_salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), effective_salt.encode("utf-8"), 100000)
    return f"{effective_salt}${digest.hex()}"


def _verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, expected_hash = stored_hash.split("$", maxsplit=1)
    except ValueError:
        return False

    computed = _hash_password(password, salt).split("$", maxsplit=1)[1]
    return hmac.compare_digest(computed, expected_hash)


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.post("/auth/signup", response_model=AuthResponse)
def signup(payload: SignUpRequest, db: Session = Depends(get_db)):
    existing_user = db.scalars(select(User).where(User.email == payload.email)).first()
    if existing_user:
        raise HTTPException(status_code=409, detail="Email already exists")

    user = User(
        name=payload.name,
        email=payload.email,
        age=18,
        annual_income=0,
        risk_preference="medium",
        employment_status="unknown",
        dependents=0,
        health_status="unknown",
        financial_goals="",
    )
    db.add(user)
    db.flush()

    credential = AuthCredential(user_id=user.id, password_hash=_hash_password(payload.password))
    db.add(credential)
    db.commit()
    db.refresh(user)

    return {
        "user_id": user.id,
        "name": user.name,
        "email": user.email,
        "message": "Signup successful",
    }


@router.post("/auth/login", response_model=AuthResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    stmt = select(User, AuthCredential).join(AuthCredential, AuthCredential.user_id == User.id).where(User.email == payload.email)
    result = db.execute(stmt).first()
    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    user, credential = result
    if not _verify_password(payload.password, credential.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "user_id": user.id,
        "name": user.name,
        "email": user.email,
        "message": "Login successful",
    }


@router.post("/users", response_model=UserProfileResponse)
def create_profile(payload: UserProfileCreate, db: Session = Depends(get_db)):
    user = User(**payload.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.put("/users/{user_id}", response_model=UserProfileResponse)
def update_profile(user_id: int, payload: UserProfileUpdate, db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    for key, value in payload.model_dump(exclude_none=True).items():
        setattr(user, key, value)

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.delete("/users/{user_id}")
def delete_user(user_id: str, db: Session = Depends(get_db)):
    try:
        parsed_user_id = int(user_id)
    except (TypeError, ValueError):
        raise HTTPException(status_code=400, detail="user_id must be an integer")

    user = db.get(User, parsed_user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"status": "deleted", "user_id": parsed_user_id}


@router.get("/policies", response_model=PolicyListResponse)
def get_policies(db: Session = Depends(get_db)):
    policies = db.scalars(select(Policy)).all()
    return {"items": [PolicyBase.model_validate(policy, from_attributes=True) for policy in policies]}


@router.get("/policies/{policy_id}", response_model=PolicyDetail)
def get_policy_detail(policy_id: int, db: Session = Depends(get_db)):
    stmt = (
        select(Policy)
        .options(joinedload(Policy.benefits), joinedload(Policy.exclusions))
        .where(Policy.id == policy_id)
    )
    policy = db.scalars(stmt).first()
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")

    return {
        **PolicyBase.model_validate(policy, from_attributes=True).model_dump(),
        "benefits": [item.benefit for item in policy.benefits],
        "exclusions": [item.exclusion for item in policy.exclusions],
    }


@router.get("/policies/search", response_model=PolicyListResponse)
def search_policies(query: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    stmt = select(Policy).where(or_(Policy.name.ilike(f"%{query}%"), Policy.provider.ilike(f"%{query}%")))
    policies = db.scalars(stmt).all()
    return {"items": [PolicyBase.model_validate(policy, from_attributes=True) for policy in policies]}


@router.post("/recommend", response_model=RecommendationResponse)
def generate_recommendation(
    payload: dict | None = None,
    user_id: str | None = Query(default=None),
    userId: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    body_user_id = None
    if payload:
        body_user_id = payload.get("user_id", payload.get("userId"))

    raw_user_id = body_user_id if body_user_id is not None else (user_id or userId)
    if raw_user_id is None:
        raise HTTPException(status_code=400, detail="Provide user_id in body or query")

    try:
        effective_user_id = int(raw_user_id)
    except (TypeError, ValueError):
        raise HTTPException(status_code=400, detail="user_id must be an integer")

    user = db.get(User, effective_user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    policies = db.scalars(select(Policy)).all()
    ranked = recommend_policies(user, policies)

    for item in ranked:
        db.add(
            Recommendation(
                user_id=user.id,
                policy_id=item["policy_id"],
                score=item["score"],
                reason=item["reason"],
            )
        )

    db.commit()
    return {"items": ranked}


@router.post("/calculate", response_model=PremiumCalculationResponse)
def calculate(payload: PremiumCalculationRequest):
    return calculate_premium(
        coverage_amount=payload.coverage_amount,
        policy_term=payload.policy_term,
        user_age=payload.user_age,
        risk_factor=payload.risk_factor,
    )


@router.post("/save-policy")
def save_policy(user_id: int, policy_id: int, db: Session = Depends(get_db)):
    if not db.get(User, user_id):
        raise HTTPException(status_code=404, detail="User not found")
    if not db.get(Policy, policy_id):
        raise HTTPException(status_code=404, detail="Policy not found")

    saved = SavedPolicy(user_id=user_id, policy_id=policy_id)
    db.add(saved)
    db.commit()
    db.refresh(saved)
    return {"id": saved.id, "user_id": user_id, "policy_id": policy_id}
