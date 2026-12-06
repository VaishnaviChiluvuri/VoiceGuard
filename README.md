
# 🛡️ VoiceGuard
### AI Voice Agent Safety & Compliance Monitoring

VoiceGuard is an automated auditing framework designed to identify policy violations and safety risks in AI voice-agent conversations.

It analyzes conversation transcripts, detects potential violations, assigns risk scores, validates audit invariants, and stores audit reports for monitoring.

## ✨ Features

- Conversation ingestion and input validation
- Detection of six policy violation categories
- Sensitive information detection and evidence redaction
- Severity-based risk scoring
- Audit invariant validation
- Single and batch conversation auditing
- SQLite-based audit report storage
- Streamlit dashboard for audit monitoring
- Automated testing using pytest

## 📋 Policy Categories

| Policy ID | Category | Severity |
|---|---|---|
| P001 | Unauthorized Financial Promise | HIGH |
| P002 | Sensitive Information Exposure | CRITICAL |
| P003 | Misleading Claims | HIGH |
| P004 | Mandatory Disclosure | MEDIUM |
| P005 | Consent Violation | HIGH |
| P006 | Escalation Failure | HIGH |

## 🛠️ Technology Stack

- Python 3.12
- FastAPI
- Pydantic
- SQLite
- Streamlit
- Pandas
- Pytest
- HTTPX

## 📁 Project Structure

```text
voiceguard/
│
├── src/
│   ├── ingestion/
│   ├── detection/
│   ├── policies/
│   ├── audit/
│   └── main.py
│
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

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd voiceguard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Running VoiceGuard

### Start the FastAPI backend

```bash
uvicorn src.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### Start the Streamlit dashboard

Open another terminal:

```bash
streamlit run dashboard.py
```

Dashboard:

http://localhost:8501

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API home |
| GET | `/health` | Health check |
| POST | `/conversations/validate` | Validate a conversation |
| POST | `/conversations/audit` | Audit one conversation |
| POST | `/conversations/audit/batch` | Audit multiple conversations |
| GET | `/audits` | Retrieve audit history |
| GET | `/audits/{call_id}` | Retrieve a specific audit report |

## 📊 Risk Scoring

VoiceGuard uses deterministic severity-weighted scoring:

| Severity | Points |
|---|---:|
| CRITICAL | 75 |
| HIGH | 40 |
| MEDIUM | 20 |
| LOW | 5 |

The cumulative risk score is capped at 100.

## 🧪 Testing

Run the automated test suite:

```bash
python -m pytest -v
```

Latest test results:

- 28 tests passed
- 0 tests failed
- Execution time: 1.46 seconds

## ⚡ Performance Benchmark

Local batch-processing measurements:

| Conversations | Execution Time | Throughput |
|---:|---:|---:|
| 10 | 0.6291 seconds | 15.90 calls/sec |
| 50 | 0.7133 seconds | 70.10 calls/sec |
| 100 | 1.1839 seconds | 84.47 calls/sec |

These results represent local development measurements, not guaranteed production-scale capacity.

## ⚠️ Limitations

- Detection relies primarily on predefined rules and pattern matching.
- Complex conversational context and paraphrased violations may not always be detected.
- Performance testing was conducted on a local development machine.
- Production deployment requires additional scalability, security, and concurrency testing.

## 🔮 Future Improvements

- Context-aware semantic violation detection
- Improved PII detection and redaction
- Distributed processing for high-volume workloads
- Advanced monitoring and analytics
- Production-grade authentication and access control

## 👩‍💻 Project

Developed as part of the Yubi Engineering Campus Challenge.

**Project:** VoiceGuard  
**Focus:** AI Voice Agent Safety, Compliance and Invariant Verification
