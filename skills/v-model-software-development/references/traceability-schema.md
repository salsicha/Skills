# Bidirectional Traceability Schema & Annotation Standard

This reference defines the canonical artifact IDs, bidirectional link rules,
source/test annotation syntax, and Requirements Traceability Matrix (`rtm.csv`)
format enforced by [`../scripts/verify_traceability.py`](../scripts/verify_traceability.py).

---

## 1. Canonical Identifier Taxonomy

Use uppercase prefixes with zero-padded 3-digit (or wider) sequential numbers.
Never reuse retired IDs; mark deprecated items `DEPRECATED` with rationale.

| Prefix | Artifact Type | Defined In | Typical Parent (`Traces-To`) | Typical Child / Verification |
| :--- | :--- | :--- | :--- | :--- |
| `SYS-REQ-###` | System Requirement | `01-conops-and-system-reqs.md` | Stakeholder / Mission | `HLR`, `SSR`, `AT` |
| `HLR-###` | High-Level SW Requirement | `02-software-requirements-spec.md` | `SYS-REQ` | `ARCH`, `ICD`, `LLR`, `ST` |
| `SSR-###` | Software Safety Requirement *(optional)* | `02-software-requirements-spec.md` | `SYS-REQ`, `HAZ` | `ARCH`, `LLR`, `ST` |
| `HAZ-###` | System/SW Hazard *(optional)* | `03-derisk-and-hazard-plan.md` | Hazard Analysis | `SSR`, `HLR`, `ST`, `AT` |
| `RSK-###` | Technical / Schedule Risk | `03-derisk-and-hazard-plan.md` | Project Scope | `SPIKE`, `ADR`, `TKT` |
| `SPIKE-###` | De-Risk Spike / Prototype | `03-derisk-and-hazard-plan.md` | `RSK`, `ARCH` | `ADR`, `ARCH`, `LLR` |
| `ARCH-###` | Architecture Component | `04-architecture-and-icd.md` | `HLR`, `SSR` | `LLR`, `DES`, `IT`, `SRC` |
| `ICD-###` | Interface Control Definition | `04-architecture-and-icd.md` | `SYS-REQ`, `HLR`, `ARCH` | `LLR`, `IT`, `SRC` |
| `ADR-###` | Architecture Decision Record | `04-architecture-and-icd.md` | `HLR`, `RSK`, `SPIKE` | `ARCH`, `DES` |
| `GUIDE-###` | Technical Guide Rule/Section | `05-technical-guide.md` | `SYS-REQ`, `ARCH` | CI / Review Checklists |
| `MS-###` | Timeline Milestone / Gate | `06-timeline-and-milestones.md` | Project Plan | `TKT` |
| `TKT-###` | Issue Ticket / CR / PR | `tickets/TKT-###-*.md` | `HLR`, `SSR`, `ARCH`, `LLR`, `RSK`, `MS` | `RFC`, Commits, `SRC`, `VR` |
| `RFC-###` | Request for Comments (Pre-Branch) | `docs/v-model/rfcs/RFC-###-*.md` | `SYS-REQ`, `HLR`, `SSR`, `ARCH`, `LLR`, `DES`, `RSK`, `TKT` | Branch, Commits, `SRC`, `VR` |
| `LLR-###` | Low-Level SW Requirement | `07-detailed-design-spec.md` | `HLR`, `SSR`, `ARCH`, `ICD` | `DES`, `SRC`, `UT` |
| `DES-###` | Detailed Design Unit | `07-detailed-design-spec.md` | `ARCH`, `LLR` | `SRC`, `UT` |
| `DER-###` | Derived Requirement | `04-*` or `07-*` | `ARCH`, `DES`, `ADR` *(+ `Safety-Impact` with `--safety-critical`)* | `LLR`, `SRC`, `UT`, `ST` |
| `UT-###` | Unit Verification Case | `08-verification-plan.md` & `tests/unit/` | `LLR`, `DES`, `DER` | `VR` |
| `IT-###` | Integration Verification Case | `08-verification-plan.md` & `tests/integration/` | `ARCH`, `ICD` | `VR` |
| `ST-###` | System Verification Case | `08-verification-plan.md` & `tests/system/` | `HLR`, `SSR`, `HAZ`, `DER` | `VR` |
| `AT-###` | Acceptance Validation Case | `08-verification-plan.md` & `tests/acceptance/` | `SYS-REQ` | `VR` |
| `VR-###` | Verification / Validation Result | `09-verification-report.md` | `UT`, `IT`, `ST`, `AT` | Release Sign-Off |

---

## 2. End-to-End Traceability Chain

```text
SYS-REQ-001
 ├──> HLR-001 ──> ARCH-001 / ICD-001 ──> LLR-001 / DES-001 ──> TKT-001 ──> src/module.ext
 │       │              │                       │
 │       │              │                       └──> UT-001 ──> VR-001 (PASS)
 │       │              └──> IT-001 ──> VR-010 (PASS)
 │       └──> ST-001 ──> VR-020 (PASS)
 └──> AT-001 ──> VR-030 (PASS)

HAZ-001 ──> SSR-001 ──> ARCH-002 ──> LLR-005 ──> src/fdir.ext ──> UT-005 / ST-005 ──> VR-025 (PASS)

DER-001 (Safety-Impact: SIA-NONE | HAZ-002) ──> LLR-009 ──> src/helper.ext ──> UT-009 ──> VR-009 (PASS)
```

---

## 3. Markdown Definition Format (Machine-Parseable)

To enable automated auditing by `verify_traceability.py`, define every artifact
in `docs/v-model/*.md` and `tickets/*.md` using a heading with the ID followed
immediately by structured metadata bullet lines:

```markdown
### HLR-001: Request Retry Timeout Guard

- **Traces-To**: SYS-REQ-001
- **Verification-Method**: Test
- **Status**: BASELINED
- **Statement**: The service shall abort an upstream retry cycle and return `ERR_UPSTREAM_TIMEOUT` within 500 ms of the initial request timestamp.
- **Acceptance-Criteria**: Elapsed latency is <= 500 ms and error code equals `ERR_UPSTREAM_TIMEOUT` across 100% of simulated stall trials.

*(Optional safety-overlay fields such as `DAL: A` or `Mitigates: HAZ-###` can
be added directly to the same block without changing the format.)*
```

Recognized metadata keys parsed by `verify_traceability.py`:
- `Traces-To` (parent links — backward traceability)
- `Verifies` (for `UT`, `IT`, `ST`, `AT`, `VR` — links to verified IDs)
- `Mitigates` (for `SSR`, `HLR`, `ARCH`, `SPIKE` — links to `HAZ`/`RSK`)
- `Safety-Impact` (optional in `Standard` mode; required for `DER-###` when
  running with `--safety-critical`: `SIA-NONE` or `HAZ-###`)
- `Milestone` (for `TKT-###`: `MS-###`)
- `Depends-On` (for `TKT-###`: prerequisite `TKT-###`)
- `Result` / `Status` (for `VR-###`: `PASS`, `FAIL`, `BLOCKED`, `WAIVED`)

---

## 4. Source Code & Test Annotation Syntax

Every production source file in `src/` and every test file in `tests/` MUST
embed `@trace` annotations in native language comments so static tooling can
verify 100% code-to-requirement and test-to-requirement traceability.

### Syntax
```text
@trace <ID>[, <ID> ...]
```
Optional exempt marker for purely generated/boiler-plate entry files (must be
justified):
```text
@trace-exempt <reason>
```

### Language Examples

**C / C++ / Rust / Go / Java / TypeScript:**
```c
/* @trace LLR-001, LLR-002, ARCH-001, DES-001 */
status_t evaluate_mode_guard(const imu_sample_t *ch_a, const imu_sample_t *ch_b) {
    /* @trace SSR-001 */
    if (ch_a == NULL || ch_b == NULL) {
        return STATUS_FAULT_NULL_INPUT;
    }
    ...
}
```

**Python / Shell / YAML / Makefiles:**
```python
# @trace LLR-001, ARCH-001, DES-001
def evaluate_mode_guard(ch_a: ImuSample, ch_b: ImuSample) -> ModeStatus:
    ...
```

**Ada / SPARK:**
```ada
-- @trace LLR-001, ARCH-001, DES-001
function Evaluate_Mode_Guard (Ch_A, Ch_B : Imu_Sample) return Mode_Status is
```

**Unit / Integration / System / Acceptance Tests:**
```python
# @trace UT-001, LLR-001, SSR-001
def test_mode_guard_triggers_safe_mode_on_imu_disagreement():
    ...
```

---

## 5. Master RTM CSV Schema (`docs/v-model/rtm.csv`)

Maintain `docs/v-model/rtm.csv` as the single-pane master summary. Multi-value
cells use semicolons (`;`) with no spaces or single spaces.

| Column | Required | Description |
| :--- | :--- | :--- |
| `sys_req_id` | Yes (or `DERIVED`) | Parent `SYS-REQ-###` (or `DERIVED` for `DER-###`) |
| `hlr_id` | Yes | `HLR-###`, `SSR-###`, or `DER-###` |
| `hazard_or_risk_id` | Optional | Linked `HAZ-###` / `RSK-###` / `SIA-NONE` |
| `arch_or_icd_id` | Yes | `ARCH-###` and/or `ICD-###` |
| `llr_or_des_id` | Yes | `LLR-###` and/or `DES-###` |
| `ticket_id` | Yes | `TKT-###` implementing/tracking this item |
| `code_artifacts` | Yes (Phase 8+) | Relative paths (and optional `::symbol`) in `src/` |
| `verification_method` | Yes | `Test`, `Analysis`, `Inspection`, or `Demonstration` |
| `verification_cases` | Yes (Phase 9+) | `UT-###;IT-###;ST-###;AT-###` |
| `verification_result_id` | Yes (Phase 12) | `VR-###` linking to recorded evidence |
| `status` | Yes | `DRAFT`, `BASELINED`, `IMPLEMENTED`, `VERIFIED_PASS`, `VERIFIED_FAIL`, `WAIVED` |

---

## 6. Commit & Pull Request Traceability Convention

Every git commit and pull request must carry traceability trailers:

```text
feat(fdir): implement dual-channel IMU disagreement guard

Implements the deterministic 50 ms mode transition guard for dual-channel
IMU divergence detection per DES-001.

RFC: RFC-001
Ticket: TKT-014
Traces-To: LLR-001, SSR-001, ARCH-001
Verified-By: UT-001, UT-002
```
