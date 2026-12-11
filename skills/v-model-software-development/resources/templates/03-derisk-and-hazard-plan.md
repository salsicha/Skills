# De-Risk Plan & Technical Spikes *(with Optional Hazard Analysis)*

- **Document ID**: `DERISK-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (PDR)`

> **Spike Quarantine Rule**: All experimental code for `SPIKE-###` MUST reside
> in `spikes/<SPIKE-ID>/` and MUST NEVER be copied or linked into `src/`.
> Convert spike findings into `ADR-###`, `ARCH-###`, and `LLR-###` before
> clean V-Model implementation.

---

## 1. Preliminary Hazard Analysis (`HAZ-###`) *(Optional — High-Assurance / Aerospace Overlay)*

*(Omit this section for non-safety-critical `Standard` projects. When used under
ARP4761 / DO-178C, classify severity as `Catastrophic (DAL A)` | `Hazardous
(DAL B)` | `Major (DAL C)` | `Minor (DAL D)` | `No Safety Effect (DAL E)`.)*

### HAZ-001: <Hazard Title>

- **Traces-To**: SYS-REQ-002
- **Severity**: Catastrophic | Hazardous | Major | Minor
- **Assigned-DAL**: `<A–D>`
- **Hazard-Description**: `<System-level hazardous state or failure condition>`
- **Potential-Causes**: `<Software, sensor, timing, arithmetic, or interface causes>`
- **Mitigated-By**: SSR-001
- **Verification-Required**: ST-002, AT-002
- **Residual-Risk**: `<Acceptable after mitigation / justification>`

---

## 2. Technical & Program Risk Register (`RSK-###`)

Score = `Likelihood (1–5) × Impact (1–5)`. Any score >= 12 requires an active
mitigation plan, early-warning trigger, and (for technical risks) a `SPIKE-###`.

### RSK-001: <Risk Title>

- **Traces-To**: HLR-001
- **Category**: Technical | Timing/WCET | Hardware/ICD | Toolchain | Schedule | COTS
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

## 3. De-Risk Spikes & Prototypes (`SPIKE-###`)

### SPIKE-001: <Time-Boxed Technical Investigation Title>

- **Traces-To**: RSK-001
- **Time-Box**: `<e.g., 2 days / 8 hours>`
- **Quarantine-Path**: `spikes/SPIKE-001/`
- **Status**: PLANNED | IN_PROGRESS | COMPLETED
- **Hypothesis / Unknown to Retire**: `<Specific technical question with quantitative target>`
- **Pass / Fail Exit Criterion**: `<Exact measurement that proves feasibility>`
- **Empirical Findings**: `<Measurements, benchmarks, failure modes discovered>`
- **Decision / Follow-On Artifacts**: `<ADR-001, ARCH-001, updated RSK-001 score>`
