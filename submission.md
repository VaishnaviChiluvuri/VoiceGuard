
# VoiceGuard – Yubi Engineering Campus Challenge

## 1. Problem Definition

AI voice agents can generate unauthorized financial promises, expose sensitive information, make misleading claims, miss mandatory disclosures, violate consent requirements, or fail to escalate customer requests.

VoiceGuard addresses this problem by providing an automated framework to audit voice-agent conversation transcripts and identify potential safety and compliance violations.

## 2. Solution Approach and Use Case

VoiceGuard accepts structured conversation transcripts through REST APIs. It validates incoming data, analyzes agent messages against six configurable policy categories, generates violation reports, and calculates a severity-based risk score.

The system supports individual and batch auditing. Audit reports are stored in SQLite and can be inspected through a Streamlit monitoring dashboard.

The intended use case is compliance monitoring of AI-powered customer-service and financial voice agents.

## 3. Architecture and Technical Approach

The system consists of:

- **FastAPI:** Exposes conversation validation, single-audit, batch-audit, and report retrieval endpoints.
- **Pydantic:** Validates incoming conversation structures and rejects invalid fields.
- **Detection Engine:** Uses configurable phrase and pattern-based rules for six policy categories.
- **Risk Scoring:** Calculates a deterministic severity-weighted score capped at 100.
- **Invariant Validation:** Checks violation call IDs, message indexes, and severity values.
- **SQLite:** Persists structured audit reports.
- **Streamlit:** Displays audit history, risk distribution, and individual reports.

Sensitive information identified in violation evidence is redacted before being included in reports.

## 4. Invariants, Concurrency and Edge Conditions

VoiceGuard enforces the following invariants:

1. Every violation must reference the conversation's call ID.
2. Every violation must contain a valid message index.
3. Every violation must use an approved severity level.
4. Duplicate call IDs within a batch are rejected.
5. Invalid speakers, missing fields, and empty message lists are rejected during input validation.

Batch requests are processed sequentially in the current implementation. SQLite transactions provide persistence for audit reports. Production deployment would require further concurrency and load testing.

## 5. Empirical Benchmarks

Automated testing using pytest:

- 28 tests passed.
- 0 tests failed.
- Test execution time: 1.46 seconds.

Local API batch benchmark:

| Batch Size | Execution Time | Throughput |
|---|---:|---:|
| 10 | 0.6291 s | 15.90 calls/s |
| 50 | 0.7133 s | 70.10 calls/s |
| 100 | 1.1839 s | 84.47 calls/s |

The maximum tested batch size was 100 conversations. These measurements represent local development performance and do not establish production capacity for 100,000 daily calls.

## 6. Trade-offs and Scalability Limitations

The current rule-based detection engine is deterministic, explainable, and lightweight. However, phrase matching may miss paraphrased violations, misunderstand negation, or fail to interpret complex conversational context.

SQLite is suitable for the current prototype but may become a bottleneck under concurrent high-volume workloads. Future improvements include semantic detection, distributed processing, stronger contextual analysis, and production-grade database infrastructure.

## 7. AI Assistance Audit Log

AI assistance was used for implementation guidance, debugging, test-case development, and documentation.

Example of an AI-generated logic issue identified during development: a batch request initially used the single-conversation endpoint, resulting in a validation error because the payload structure did not match the endpoint schema.

The issue was diagnosed by checking the API endpoint and request structure. The request was corrected to use the batch-audit endpoint with a `conversations` array.

All generated code and recommendations were reviewed and tested locally before inclusion.
