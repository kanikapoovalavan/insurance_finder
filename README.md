# Smart Insurance Discovery and Benefit Evaluation System

A full-stack mobile application that helps users:

- Discover insurance policies.
- Receive rule-based insurance recommendations.
- Calculate insurance premiums and estimated maturity benefits.
- Save policies for future comparison.

## Tech Stack

### Frontend
- React Native
- Expo
- TypeScript
- React Navigation

### Backend
- FastAPI
- SQLAlchemy
- Pydantic
- Uvicorn

### Database
- PostgreSQL

## Project Structure

```
insurance/
├── backend/
│   ├── app/
│   ├── requirements.txt
│   ├── .env.example
│   └── ...
├── frontend/
│   ├── App.tsx
│   ├── src/
│   ├── package.json
│   └── ...
└── database/
    └── schema.sql
```

## Backend APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/health` | Health check |
| POST | `/api/users` | Create user profile |
| PUT | `/api/users/{user_id}` | Update user profile |
| GET | `/api/policies` | Get all policies |
| GET | `/api/policies/{policy_id}` | Get policy details |
| GET | `/api/policies/search?query=` | Search policies |
| POST | `/api/recommend` | Generate recommendations |
| POST | `/api/calculate` | Calculate premium |
| POST | `/api/save-policy` | Save policy |

---

# Backend Setup

## 1. Navigate to backend

```bash
cd backend
```

## 2. Create virtual environment

### Windows

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Configure environment variables

Copy the example file:

### Windows

```bash
copy .env.example .env
```

### macOS/Linux

```bash
cp .env.example .env
```

Update the database credentials inside `.env`.

## 5. Create PostgreSQL database

```sql
CREATE DATABASE insurance;
```

Import the schema:

```bash
psql -U postgres -d insurance -f ../database/schema.sql
```

## 6. Start the backend

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

# Frontend Setup

```bash
cd frontend
npm install
npx expo start
```

Then:

- Press **a** for Android Emulator
- Press **w** for Web
- Scan the QR code using Expo Go on Android/iOS

---

## Environment Variables

Create a `.env` file inside the backend directory.

Example:

```env
DATABASE_URL=postgresql+psycopg2://<username>:<password>@localhost:5432/insurance
```

---

## Recommendation Logic

Policies are ranked using:

- Risk preference compatibility
- Premium affordability
- User age
- Number of dependents

---

## Premium Calculation

Inputs

- Coverage amount
- Policy term
- User age
- Risk factor

Outputs

- Monthly premium
- Annual premium
- Estimated maturity benefit

---

## License

This project is developed for educational purposes.