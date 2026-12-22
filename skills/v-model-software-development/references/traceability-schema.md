# Bidirectional Traceability Schema & Annotation Standard

This reference defines the canonical artifact IDs, bidirectional link rules,
source/config/test annotation syntax, and Requirements Traceability Matrix
(`rtm.csv`) format enforced by
[`../scripts/verify_traceability.py`](../scripts/verify_traceability.py).

---

## 1. Canonical Identifier Taxonomy

Use uppercase prefixes with zero-padded 3-digit (or wider) sequential numbers.
Never reuse retired IDs; mark deprecated items `DEPRECATED` with rationale.

| Prefix | Artifact Type | Defined In | Typical Parent (`Traces-To`) | Typical Child / Verification |
| :--- | :--- | :--- | :--- | :--- |
| `SYS-REQ-###` | System Requirement | `01-conops-and-system-reqs.md` | Stakeholder / Goals | `HLR`, `SSR`, `AT` |
| `HLR-###` | High-Level SW Requirement | `02-software-requirements-spec.md` | `SYS-REQ` | `ARCH`, `ICD`, `LLR`, `ST` |
| `SSR-###` | Critical / Safety Requirement *(optional)* | `02-software-requirements-spec.md` | `SYS-REQ`, `HAZ` | `ARCH`, `LLR`, `ST` |
| `HAZ-###` | Critical Failure Mode / Hazard *(optional)* | `03-derisk-and-hazard-plan.md` | Failure Analysis | `SSR`, `HLR`, `ST`, `AT` |
| `RSK-###` | Technical / Dependency / Schedule Risk | `03-derisk-and-hazard-plan.md` | Project Scope | `SPIKE`, `ADR`, `TKT` |
| `SPIKE-###` | De-Risk Spike / Prototype | `03-derisk-and-hazard-plan.md` | `RSK`, `ARCH` | `ADR`, `ARCH`, `LLR` |
| `ARCH-###` | Architecture Component | `04-architecture-and-icd.md` | `HLR`, `SSR` | `LLR`, `DES`, `IT`, `SRC` |
| `ICD-###` | Interface / Dependency Contract | `04-architecture-and-icd.md` | `SYS-REQ`, `HLR`, `ARCH` | `LLR`, `IT`, `SRC` |
| `ADR-###` | Architecture Decision Record | `04-architecture-and-icd.md` | `HLR`, `RSK`, `SPIKE` | `ARCH`, `DES` |
| `GUIDE-###` | Technical Guide Rule/Section | `05-technical-guide.md` | `SYS-REQ`, `ARCH` | CI / Review Checklists |
| `MS-###` | Timeline Milestone / Gate | `06-timeline-and-milestones.md` | Project Plan | `TKT` |
| `TKT-###` | Issue Ticket / CR / Defect | `tickets/TKT-###-*.md` | `HLR`, `SSR`, `ARCH`, `LLR`, `CFG`, `RSK`, `MS` | `RFC`, Commits, `SRC`, `VR` |
| `RFC-###` | Pre-Branch Request for Comments | `docs/v-model/rfcs/RFC-###-*.md` | `SYS-REQ`, `HLR`, `SSR`, `ARCH`, `LLR`, `DES`, `CFG`, `RSK`, `TKT` | Branch, Commits, `SRC`, `VR` |
| `LLR-###` | Low-Level SW Requirement | `07-detailed-design-spec.md` | `HLR`, `SSR`, `ARCH`, `ICD`, `DER` | `DES`, `SRC`, `UT` |
| `DES-###` | Detailed Design Unit | `07-detailed-design-spec.md` | `ARCH`, `LLR`, `ICD`, `DER` | `SRC`, `UT` |
| `CFG-###` | Configuration / Parameter Data Spec | `07-detailed-design-spec.md` | `SYS-REQ`, `HLR`, `SSR`, `ARCH`, `ICD`, `LLR` | `config/`, `UT`, `IT` |
| `DER-###` | Derived Requirement | `04-*` or `07-*` | `ARCH`, `DES`, `ADR`, `LLR` *(+ `Impact` rationale)* | `LLR`, `SRC`, `UT`, `ST` |
| `UT-###` | Unit / Config Verification Case | `08-verification-plan.md` & `tests/unit/` | `LLR`, `DES`, `DER`, `CFG` | `VR` |
| `IT-###` | Integration / Built-Artifact Case | `08-verification-plan.md` & `tests/integration/` | `ARCH`, `ICD`, `CFG` | `VR` |
| `ST-###` | System Verification Case | `08-verification-plan.md` & `tests/system/` | `HLR`, `SSR`, `HAZ`, `DER` | `VR` |
| `AT-###` | Acceptance Validation Case | `08-verification-plan.md` & `tests/acceptance/` | `SYS-REQ`, `HAZ` | `VR` |
| `VR-###` | Verification / Validation Result | `09-verification-report.md` | `UT`, `IT`, `ST`, `AT` | Release Sign-Off |

---

## 2. End-to-End Traceability Chain

```text
SYS-REQ-001
 ├──> HLR-001 ──> ARCH-001 / ICD-001 ──> LLR-001 / DES-001 / CFG-001 ──> TKT-001 ──> RFC-001 ──> src/ & config/
 │       │              │                       │
 │       │              │                       └──> UT-001 ──> VR-001 (PASS)
 │       │              └──> IT-001 ──> VR-002 (PASS)
 │       └──> ST-001 ──> VR-003 (PASS)
 └──> AT-001 ──> VR-004 (PASS)

DER-001 (Impact: <rationale or HAZ-###>) ──> LLR-002 ──> src/helper.ext ──> UT-002 ──> VR-005 (PASS)
```

---

## 3. Markdown Definition Format (Machine-Parseable)

Define every artifact in `docs/v-model/**/*.md` and `tickets/*.md` with a
heading starting with the canonical ID followed immediately by structured
metadata bullet lines:

```markdown
### HLR-001: Request Retry Timeout Guard

- **Traces-To**: SYS-REQ-001
- **Verification-Method**: Test
- **Status**: BASELINED
- **Statement**: The service shall abort an upstream retry cycle and return `ERR_UPSTREAM_TIMEOUT` within 500 ms of the initial request timestamp.
- **Acceptance-Criteria**: Elapsed latency is <= 500 ms and error code equals `ERR_UPSTREAM_TIMEOUT` across 100% of simulated stall trials.
```

Recognized metadata keys parsed by `verify_traceability.py`:
- `Traces-To` (backward parent links)
- `Verifies` (for `UT`, `IT`, `ST`, `AT`, `VR`)
- `Mitigates` / `Mitigated-By` (links between `HAZ`/`RSK` and mitigations)
- `Impact` / `Safety-Impact` (impact review note on `DER-###`)
- `Milestone` (for `TKT-###`: `MS-###`)
- `Depends-On` (for `TKT-###` / `MS-###`)
- `Result` / `Status` (for `VR-###`: `PASS`, `FAIL`, `BLOCKED`, `WAIVED`)

---

## 4. Source Code, Configuration & Test Annotation Syntax

Every production source file in `src/`, every test file in `tests/`, and every
comment-capable parameter file in `config/` carries `@trace` annotations so
static auditing verifies 100% artifact traceability.

### Syntax
```text
@trace <ID>[, <ID> ...]
```
Exempt marker for genuinely non-behavioral generated/boilerplate files (or
JSON config files tracked via `rtm.csv` and checksummed in the manifest):
```text
@trace-exempt <reason>
```

### Language Examples

**C / C++ / Rust / Go / Java / TypeScript:**
```ts
// @trace LLR-001, ARCH-001, DES-001, RFC-001
export function enforceRetryDeadline(startedAtMs: number, nowMs: number): RetryDecision {
    ...
}
```

**Python / YAML / TOML / Shell:**
```python
# @trace LLR-001, ARCH-001, DES-001, RFC-001
def enforce_retry_deadline(started_at_ms: int, now_ms: int) -> RetryDecision:
    ...
```

**Configuration Data (`config/timeouts.yaml`):**
```yaml
# @trace CFG-001, HLR-001
upstream_timeout_ms: 500
max_retries: 3
```
*(For comment-free formats like `.json`, record the file path in `rtm.csv` under
`code_artifacts` or include a `"_trace": ["CFG-001"]` schema field.)*

**Tests (`tests/unit/`, `tests/integration/`, `tests/system/`, `tests/acceptance/`):**
```python
# @trace UT-001, LLR-001, CFG-001
def test_retry_deadline_aborts_at_exact_500ms_boundary():
    ...
```

---

## 5. Master RTM CSV Schema (`docs/v-model/rtm.csv`)

Maintain `docs/v-model/rtm.csv` as the single-pane master summary. Multi-value
cells use semicolons (`;`).

| Column | Required | Description |
| :--- | :--- | :--- |
| `sys_req_id` | Yes (or `DERIVED`) | Parent `SYS-REQ-###` (or `DERIVED` for `DER-###`) |
| `hlr_id` | Yes | `HLR-###`, `SSR-###`, or `DER-###` |
| `hazard_or_risk_id` | Optional | Linked `RSK-###` / `HAZ-###` |
| `arch_or_icd_id` | Yes | `ARCH-###` and/or `ICD-###` |
| `llr_or_des_id` | Yes | `LLR-###`, `DES-###`, and/or `CFG-###` |
| `ticket_id` | Yes | `TKT-###` (and optionally `RFC-###`) tracking this item |
| `code_artifacts` | Yes (Phase 8+) | Relative paths (and optional `::symbol`) in `src/` and `config/` |
| `verification_method` | Yes | `Test`, `Analysis`, `Inspection`, or `Demonstration` |
| `verification_cases` | Yes (Phase 9+) | `UT-###;IT-###;ST-###;AT-###` |
| `verification_result_id` | Yes (Phase 12) | `VR-###` linking to recorded evidence |
| `status` | Yes | `DRAFT`, `BASELINED`, `IMPLEMENTED`, `VERIFIED_PASS`, `VERIFIED_FAIL`, `WAIVED` |

---

## 6. Commit & Pull Request Traceability Convention

Every git commit and pull request carries traceability trailers referencing the
pre-branch socialized RFC, ticket, requirements, and verification cases:

```text
feat(client): enforce 500 ms upstream retry deadline

Aborts upstream retries once total elapsed latency exceeds the configured
500 ms ceiling per DES-001 and CFG-001.

RFC: RFC-001
Ticket: TKT-014
Traces-To: LLR-001, CFG-001, ARCH-001
Verified-By: UT-001, IT-001
```
