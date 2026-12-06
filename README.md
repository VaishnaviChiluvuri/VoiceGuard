
# 🛡️ VoiceGuard
### AI Voice Agent Safety & Compliance Monitoring

VoiceGuard is an automated auditing system that detects policy violations and safety risks in AI voice-agent conversations. It validates transcripts, identifies violations, calculates risk scores, and stores audit reports.

## ✨ Features
- Conversation validation and batch auditing
- Detection of six policy violations
- Sensitive information detection and redaction
- Severity-based risk scoring
- Audit invariant validation
- SQLite report storage
- Streamlit monitoring dashboard
- Automated testing with pytest

## 📋 Policy Categories

| ID | Policy | Severity |
|---|---|---|
| P001 | Unauthorized Financial Promise | HIGH |
| P002 | Sensitive Information Exposure | CRITICAL |
| P003 | Misleading Claims | HIGH |
| P004 | Mandatory Disclosure | MEDIUM |
| P005 | Consent Violation | HIGH |
| P006 | Escalation Failure | HIGH |

## 🛠️ Technology Stack
Python 3.12, FastAPI, Pydantic, SQLite, Streamlit, Pandas, Pytest and HTTPX.

## 📁 Project Structure

```text
voiceguard/
├── src/
│   ├── ingestion/
│   ├── detection/
│   ├── policies/
│   ├── audit/
│   └── main.py
├── tests/
├── data/
├── dashboard.py
├── benchmark.py
├── requirements.txt
├── pytest.ini
├── README.md
└── SUBMISSION.md
```

## ⚙️ Installation

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd voiceguard
python -m venv venv
```

Activate the environment (Windows):

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 🚀 Run the Application

Start the backend:

```bash
uvicorn src.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

Start the dashboard in another terminal:

```bash
streamlit run dashboard.py
```

Dashboard: http://localhost:8501

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/conversations/validate` | Validate transcript |
| POST | `/conversations/audit` | Audit one conversation |
| POST | `/conversations/audit/batch` | Batch auditing |
| GET | `/audits` | Audit history |
| GET | `/audits/{call_id}` | Individual report |

## 📊 Risk Scoring

| Severity | Points |
|---|---:|
| CRITICAL | 75 |
| HIGH | 40 |
| MEDIUM | 20 |
| LOW | 5 |

Maximum risk score: 100.

## 🧪 Testing

Run:

```bash
python -m pytest -v
```

**Latest results:** 28 tests passed, 0 failed.

## ⚡ Performance

| Batch Size | Time | Throughput |
|---:|---:|---:|
| 10 | 0.6291 s | 15.90 calls/s |
| 50 | 0.7133 s | 70.10 calls/s |
| 100 | 1.1839 s | 84.47 calls/s |

*Measured locally; not a production capacity guarantee.*

## ⚠️ Limitations
- Rule-based detection may miss complex context and paraphrased violations.
- Production deployment requires further scalability, security and concurrency testing.

## 🔮 Future Scope
- Context-aware semantic detection
- Improved PII detection
- Distributed processing
- Advanced monitoring and analytics

**Developed for the Yubi Engineering Campus Challenge.**
