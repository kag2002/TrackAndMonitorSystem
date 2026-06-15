# Day 13 Observability Lab Report

> **Instruction**: Fill in all sections below. This report is designed to be parsed by an automated grading assistant. Ensure all tags (e.g., `[GROUP_NAME]`) are preserved.

## 1. Team Metadata
- [GROUP_NAME]: A2
- [REPO_URL]: https://github.com/kag2002/2A202600726-LeThienKhang-Day13
- [MEMBERS]:
  - Member A: Lê Thiên Khang (2A202600726) | Role: All roles (Logging, PII, Tracing, SLO, Alerts, Dashboard, Report & Demo)

---

## 2. Group Performance (Auto-Verified)
- [VALIDATE_LOGS_FINAL_SCORE]: 100/100
- [TOTAL_TRACES_COUNT]: 102
- [PII_LEAKS_FOUND]: 0

---

## 3. Technical Evidence (Group)

### 3.1 Logging & Tracing
- [EVIDENCE_CORRELATION_ID_SCREENSHOT]: img/trace_list.png
- [EVIDENCE_PII_REDACTION_SCREENSHOT]: img/pii_redaction.png
- [EVIDENCE_TRACE_WATERFALL_SCREENSHOT]: img/trace_waterfall.png
- [TRACE_WATERFALL_EXPLANATION]: The `generate` span represents the LLM call using `claude-sonnet-4-5` to generate the final response. It takes ~150ms to 800ms depending on token length, and consumes a total of 207 tokens (29 input, 178 output).

### 3.2 Dashboard & SLOs
- [DASHBOARD_6_PANELS_SCREENSHOT]: img/dashboard.png
- [SLO_TABLE]:
| SLI | Target | Window | Current Value |
|---|---:|---|---:|
| Latency P95 | < 3000ms | 28d | 2652ms |
| Error Rate | < 2% | 28d | 0.0% |
| Cost Budget | < $2.5/day | 1d | $0.21/day |

### 3.3 Alerts & Runbook
- [ALERT_RULES_SCREENSHOT]: img/alert_rules.png
- [SAMPLE_RUNBOOK_LINK]: [docs/alerts.md#L3-L15]

---

## 4. Incident Response (Group)
- [SCENARIO_NAME]: rag_slow
- [SYMPTOMS_OBSERVED]: Latency spikes in API requests, P95 latency exceeds 5000ms threshold.
- [ROOT_CAUSE_PROVED_BY]: In the trace waterfall, the retrieve span takes > 5000ms (representing 95%+ of total request time), while the generate span remains under 200ms.
- [FIX_ACTION]: Check RAG vector store connectivity, implement a timeout/fallback for retrieval, or optimize search index.
- [PREVENTIVE_MEASURE]: Set up alerts on RAG component latency and enable a cache layer for common documents.

---

## 5. Individual Contributions & Evidence

### Lê Thiên Khang
- [TASKS_COMPLETED]: Completed all tasks including Middleware Correlation IDs, Log Enrichment, PII Scrubbing, Langfuse Tracing integration, SLO & Alerting configuration, and dashboard design.
- [EVIDENCE_LINK]: https://github.com/kag2002/TrackAndMonitorSystem/commits

---

## 6. Bonus Items (Optional)
- [BONUS_COST_OPTIMIZATION]: (Description + Evidence)
- [BONUS_AUDIT_LOGS]: (Description + Evidence)
- [BONUS_CUSTOM_METRIC]: (Description + Evidence)
