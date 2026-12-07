
# 🛡️ VoiceGuard
### AI Voice Agent Safety & Invariant Verification

VoiceGuard is an automated safety and compliance monitoring system designed to identify policy violations and potential risks in AI voice-agent conversations.

It analyzes conversation transcripts, detects violations, validates audit invariants, calculates risk scores, and stores audit reports for monitoring and review.

---

## 📌 Problem Statement

AI voice agents are increasingly used in customer support and financial services. However, they may make unauthorized promises, expose sensitive information, provide misleading statements, or fail to follow required compliance procedures.

VoiceGuard addresses this problem by automatically auditing voice-agent conversations and identifying potential safety and policy violations.

## 🎯 Objectives

- Monitor AI voice-agent conversations.
- Detect policy violations automatically.
- Protect sensitive customer information.
- Verify important audit invariants.
- Calculate risk scores for conversations.
- Maintain audit history for monitoring and analysis.

## ✨ Key Features

- **Conversation Ingestion:** Accepts single and batch conversation transcripts.
- **Policy Violation Detection:** Identifies six categories of violations.
- **Sensitive Information Detection:** Detects and redacts supported PII patterns.
- **Risk Scoring:** Assigns risk levels based on violation severity.
- **Invariant Verification:** Validates audit consistency and correctness.
- **Batch Processing:** Audits multiple conversations through one API request.
- **Audit Storage:** Stores reports using SQLite.
- **Monitoring Dashboard:** Displays audit statistics and detailed reports.
- **Automated Testing:** Includes API, validation, and edge-case tests.

## 📋 Policy Categories

VoiceGuard currently checks six policy categories:

| Policy ID | Category | Severity |
|---|---|---|
| P001 | Unauthorized Financial Promise | HIGH |
| P002 | Sensitive Information Exposure | CRITICAL |
| P003 | Misleading Claims | HIGH |
| P004 | Mandatory Disclosure | MEDIUM |
| P005 | Consent Violation | HIGH |
| P006 | Escalation Failure | HIGH |

## 🔄 How VoiceGuard Works

1. **Input:** Receives conversation transcripts through REST APIs.
2. **Validation:** Checks the structure and validity of incoming data.
3. **Detection:** Analyzes messages against configured policy rules.
4. **Invariant Verification:** Checks call ID consistency, message indexes, and severity values.
5. **Risk Assessment:** Calculates a risk score based on detected violations.
6. **Storage:** Saves audit reports in an SQLite database.
7. **Visualization:** Displays results through the Streamlit dashboard.

## 🏗️ System Architecture

```text
       Conversation Transcripts
                  |
                  v
          FastAPI Backend
                  |
                  v
         Input Validation
                  |
                  v
         Policy Detection
                  |
                  v
       Invariant Verification
                  |
                  v
           Risk Scoring
                  |
                  v
          SQLite Database
                  |
                  v
        Streamlit Dashboard
```

## 🚦 Risk Scoring

VoiceGuard uses severity-based scoring to calculate the risk associated with each conversation.

| Severity | Points |
|---|---:|
| CRITICAL | 75 |
| HIGH | 40 |
| MEDIUM | 20 |
| LOW | 5 |

The total score is capped at 100.

### Risk Classification

| Risk Score | Risk Level |
|---|---|
| 0 | SAFE |
| 1–19 | LOW |
| 20–39 | MEDIUM |
| 40–74 | HIGH |
| 75–100 | CRITICAL |

## 🔐 Audit Invariants

The system validates important conditions to maintain audit correctness:

- Every violation must belong to the correct conversation.
- Message indexes must be within valid conversation boundaries.
- Every violation must have a recognized severity.
- Duplicate call IDs within a batch are rejected.
- Invalid or incomplete conversation inputs are rejected.

## 📊 Monitoring Dashboard

The Streamlit dashboard provides a centralized view of audit results.

Features include:

- Total conversations audited.
- Flagged and safe conversation counts.
- Critical-risk conversation count.
- Risk-level distribution.
- Audit history with risk-level filtering.
- Detailed inspection of individual audit reports.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core development |
| FastAPI | REST API backend |
| Pydantic | Input validation |
| SQLite | Audit report storage |
| Streamlit | Monitoring dashboard |
| Pandas | Data handling |
| Pytest | Automated testing |
| HTTPX | API testing and benchmarking |

## 📁 Project Structure

```text
VoiceGuard/
│
├── src/
│   ├── ingestion/
│   │   ├── schemas.py
│   │   └── service.py
│   │
│   ├── detection/
│   │   ├── rules.py
│   │   ├── models.py
│   │   ├── scoring.py
│   │   └── invariants.py
│   │
│   ├── policies/
│   │   └── config.py
│   │
│   ├── audit/
│   │   └── storage.py
│   │
│   └── main.py
│
├── tests/
├── data/
├── dashboard.py
├── benchmark.py
├── requirements.txt
├── pytest.ini
├── Dockerfile
├── docker-compose.yml
├── README.md
└── SUBMISSION.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd VoiceGuard
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Running the Application

### Start the Backend

```bash
uvicorn src.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### Start the Dashboard

Open another terminal and run:

```bash
streamlit run dashboard.py
```

Dashboard URL:

http://localhost:8501

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| POST | `/conversations/validate` | Validate conversation input |
| POST | `/conversations/audit` | Audit a single conversation |
| POST | `/conversations/audit/batch` | Audit multiple conversations |
| GET | `/audits` | Retrieve audit history |
| GET | `/audits/{call_id}` | Retrieve an individual audit report |

## 🧪 Testing

VoiceGuard uses Pytest for automated testing.

Run the test suite:

```bash
python -m pytest -v
```

**Latest test results:**
- Total tests: 28
- Passed: 28
- Failed: 0
- Execution time: 1.46 seconds

Tests cover policy detection, API validation, audit invariants, risk scoring, and edge cases.

## ⚡ Performance Benchmark

The following results were measured locally using batch API requests.

| Batch Size | Execution Time | Throughput |
|---:|---:|---:|
| 10 | 0.6291 sec | 15.90 calls/sec |
| 50 | 0.7133 sec | 70.10 calls/sec |
| 100 | 1.1839 sec | 84.47 calls/sec |

*These are local benchmark results and do not represent production-scale capacity.*

## ⚠️ Limitations

- Current policy detection uses rule-based patterns and keywords.
- Context-dependent violations and paraphrased statements may not always be detected.
- PII detection is limited to supported patterns.
- Batch processing is currently sequential.
- Production deployment would require further scalability, concurrency, and security testing.

## 🔮 Future Enhancements

- NLP-based contextual violation detection.
- Improved detection of paraphrased statements.
- Real-time voice conversation monitoring.
- Distributed processing for large-scale auditing.
- Enhanced PII detection and protection.
- Advanced analytics and compliance reporting.

## 💡 Expected Impact

VoiceGuard aims to improve the reliability and safety of AI voice agents by identifying potential compliance issues, protecting sensitive information, and providing transparent audit reports.

---

### Developed for Yubi Engineering Campus Challenge
**Problem Statement 4 – AI Voice Agent Safety & Invariant Verification**
