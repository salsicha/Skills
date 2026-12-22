# Detailed Design Specification, Low-Level Requirements & Config Specs (LLR / DES / CFG)

- **Document ID**: `SDD-LLR-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (CDR)`
- **Parent Baseline**: `04-architecture-and-icd.md` (`baseline-pdr-v1.0`)

---

## 1. Low-Level Requirements (`LLR-###`)

> Every `LLR-###` MUST be directly implementable and unit-testable (`UT-###`),
> and trace backward to `HLR`/`SSR` + `ARCH`/`ICD` (or `DER-###`).

### LLR-001: <Atomic Low-Level Requirement Title>

- **Traces-To**: HLR-001, ARCH-001, ICD-001
- **Verification-Method**: Test
- **Status**: DRAFT
- **Statement**: `enforce_retry_deadline(started_at_ms, now_ms, cfg)` shall return `ABORT_TIMEOUT` whenever `now_ms - started_at_ms > cfg.upstream_timeout_ms`.
- **Boundary-Conditions**:
  - `elapsed == upstream_timeout_ms` -> `ALLOW_RETRY` (threshold is strictly greater than)
  - `elapsed == upstream_timeout_ms + 1` -> `ABORT_TIMEOUT`
  - `now_ms < started_at_ms` (clock skew) or invalid `cfg` -> `ERR_INVALID_INPUT`
- **Acceptance-Criteria**: Verified via `UT-001` (normal, boundary, fault-injection) meeting coverage targets.

---

## 2. Detailed Design Units (`DES-###`)

### DES-001: <Module / Function / State Machine Design>

- **Traces-To**: ARCH-001, LLR-001
- **Target-Source-File**: `src/<module>/<file>.<ext>`
- **Latency / Memory Budget**: `<= <X> ms`, `<= <Y> KiB`

#### Data Structures & Invariants
```text
struct RetryGuardState {
    uint8_t attempt_count;        // range: 0..cfg.max_retries
    uint64_t started_at_ms;       // monotonic clock timestamp
    GuardMode mode;               // ACTIVE | ABORTED | COMPLETED
};
```

#### State Transition Table / Algorithm
| Current State | Guard Condition | Next State | Output / Side Effect |
| :--- | :--- | :--- | :--- |
| `ACTIVE` | `input_invalid` | `ABORTED` | Return `ERR_INVALID_INPUT` |
| `ACTIVE` | `elapsed > timeout_ms` | `ABORTED` | Return `ERR_UPSTREAM_TIMEOUT` |
| `ACTIVE` | `attempt_count >= max_retries` | `ABORTED` | Return `ERR_RETRY_EXHAUSTED` |
| `ACTIVE` | `elapsed <= timeout_ms` | `ACTIVE` | Increment `attempt_count`, allow retry |

---

## 3. Configuration & Parameter Data Specifications (`CFG-###`)

> Specify every external config file, lookup table, or feature flag set in
> `config/` that changes software behavior.

### CFG-001: <Configuration / Parameter Set Name>

- **Traces-To**: HLR-001, ARCH-001
- **Config-File**: `config/<name>.yaml`
- **Verification-Method**: Test + Inspection
- **Validation-Policy**: Validated in CI and strictly at startup; invalid files fail fast with `ERR_INVALID_CONFIG`.

| Key | Type | Units | Valid Range / Enum | Default / Fallback | Cross-Field Invariant |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `upstream_timeout_ms` | `int` | `ms` | `50..30000` | `500` | Must exceed per-attempt connect timeout |
| `max_retries` | `int` | count | `0..5` | `3` | — |

---

## 4. Derived Detailed-Design Requirements (`DER-###`)

### DER-002: <Derived Low-Level Requirement>

- **Traces-To**: DES-001
- **Impact**: `<None / Affects reliability, timing, or HAZ-###>`
- **Verification-Method**: Test | Analysis
- **Statement**: `<Exact requirement on monotonic clock usage, counter saturation, etc.>`
- **Rationale**: `<Why required and impact analysis>`

---

## 5. CDR Sign-Off Checklist

- [ ] Architecture & Detailed Design Review Checklist passed (`engineering-and-review-standards.md`)
- [ ] 100% of `HLR-###`, `ARCH-###`, and `ICD-###` (plus any `SSR-###`) decomposed into `LLR`/`DES`/`CFG`
- [ ] Every `LLR-###` and `CFG-###` has explicit normal, boundary, and error criteria
- [ ] All `DER-###` documented with rationale and impact review
- [ ] `rtm.csv` updated with `LLR`/`DES`/`CFG` mappings
- [ ] Approved by: `<Name / Role / Date>`
