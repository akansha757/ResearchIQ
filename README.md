
# ResearchIQ – AI Research Intelligence Platform

ResearchIQ is an AI-powered research platform that collects news articles, extracts article content, and generates meaningful research insights using Artificial Intelligence.

## 🚀 Features

- User Registration and Login
- Secure Password Hashing
- JWT Authentication
- Google News RSS Integration
- Automatic Article Content Extraction
- AI-powered Research Summaries
- Key Points and Conclusions
- Source References
- PostgreSQL Database Integration

## 🛠️ Tech Stack

### Backend
- Python 3.12
- FastAPI
- SQLAlchemy
- PostgreSQL
- JWT Authentication
- Argon2 Password Hashing

### AI Integration
- Groq API
- OpenAI GPT-OSS-20B

### Research & Data Extraction
- Google News RSS
- BeautifulSoup
- Requests
- Google News Decoder

## 📁 Project Structure

```text
ResearchIQ/
│
├── backend/
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   ├── main.py
│   ├── database.py
│   ├── security.py
│   └── jwt_utils.py
│
├── .gitignore
└── README.md
```

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/akansha757/ResearchIQ.git
cd ResearchIQ
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install fastapi uvicorn sqlalchemy psycopg[binary] alembic pydantic python-dotenv pwdlib[argon2] PyJWT groq feedparser requests beautifulsoup4 googlenewsdecoder
```

### 5. Configure Environment Variables

Create a `.env` file inside the `backend` folder.

Configure your own database credentials and API keys.

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=researchiq

JWT_SECRET_KEY=your_secret_key
GROQ_API_KEY=your_groq_api_key
```

Never upload your `.env` file to GitHub.

### 6. Run Backend

```powershell
cd backend
python -m uvicorn main:app --reload
```

### 7. Open API Documentation

Visit:

http://127.0.0.1:8000/docs

## 🔮 Future Enhancements

- React + TypeScript Frontend
- Research History Dashboard
- Source-based AI Citations
- PDF Research Report Generation
- Background Research Processing
- Automated Testing
- Cloud Deployment

## 👩‍💻 Developer

**Akansha Koli**

GitHub: https://github.com/akansha757

---

Built with Python, FastAPI, PostgreSQL and AI.
