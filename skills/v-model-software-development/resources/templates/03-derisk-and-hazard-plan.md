# De-Risk Plan, Failure Analysis & Technical Spikes

- **Document ID**: `DERISK-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (PDR)`

> **Spike Quarantine Rule**: All experimental code for `SPIKE-###` MUST reside
> in `spikes/<SPIKE-ID>/` and MUST NEVER be copied or imported into `src/`.
> Convert spike findings into `ADR-###`, `ARCH-###`, and `LLR-###` before
> clean V-Model implementation.

---

## 1. Technical, Dependency & Program Risk Register (`RSK-###`)

Score = `Likelihood (1–5) × Impact (1–5)`. Any score >= 12 requires an active
mitigation plan, early-warning trigger, and (for technical unknowns) a
time-boxed `SPIKE-###`.

### RSK-001: <Risk Title>

- **Traces-To**: HLR-001
- **Category**: Technical | Latency/Scale | Interface | Third-Party/Errata | Security | Schedule
- **Likelihood**: `<1–5>`
- **Impact**: `<1–5>`
- **Score**: `<1–25>`
- **Status**: OPEN | MITIGATING | RETIRED | ACCEPTED
- **Owner**: `<name>`
- **Early-Warning-Trigger**: `<Measurable indicator that risk is materializing>`
- **Mitigation-Plan**: `<Proactive actions before PDR/CDR>`
- **Contingency-Plan**: `<Fallback architecture/plan if trigger fires>`
- **Linked-Spike**: SPIKE-001
- **Tracked-By**: TKT-001

---

## 2. De-Risk Spikes & Prototypes (`SPIKE-###`)

### SPIKE-001: <Time-Boxed Technical Investigation Title>

- **Traces-To**: RSK-001
- **Time-Box**: `<e.g., 1 day / 4 hours>`
- **Quarantine-Path**: `spikes/SPIKE-001/`
- **Status**: PLANNED | IN_PROGRESS | COMPLETED
- **Hypothesis / Unknown to Retire**: `<Specific technical question with quantitative target>`
- **Pass / Fail Exit Criterion**: `<Exact measurement that proves feasibility>`
- **Empirical Findings**: `<Measurements, benchmarks, failure modes discovered>`
- **Decision / Follow-On Artifacts**: `<ADR-001, ARCH-001, updated RSK-001 score>`

---

## 3. Critical Failure Modes / Hazard Analysis (`HAZ-###`) *(Optional — High-Criticality)*

*(Omit for `Standard` projects without critical failure/safety conditions.)*

### HAZ-001: <Critical Failure Mode / Hazard Title>

- **Traces-To**: SYS-REQ-002
- **Severity**: Critical | High | Medium | Low
- **Failure-Description**: `<System-level failure condition and impact>`
- **Potential-Causes**: `<Software, dependency, timing, arithmetic, config, or interface causes>`
- **Mitigated-By**: SSR-001
- **Verification-Required**: ST-002, AT-002
- **Residual-Risk**: `<Acceptable after mitigation / justification>`
