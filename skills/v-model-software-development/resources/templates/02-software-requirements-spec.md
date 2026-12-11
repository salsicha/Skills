# Software Requirements Specification (SRS — HLR & Optional SSR)

- **Document ID**: `SRS-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (SwRR)`
- **Parent Baseline**: `01-conops-and-system-reqs.md` (`baseline-srr-v1.0`)

---

## 1. Requirements Quality Rules

Every High-Level Requirement (`HLR-###`) and Software Safety Requirement
(`SSR-###`) MUST satisfy:
1. Traces backward to at least one `SYS-REQ-###` or `HAZ-###`.
2. Expresses **what** the software shall do, not internal implementation details.
3. Contains a single atomic "shall" statement with exact units and tolerances.
4. Declares its `Verification-Method` and measurable `Acceptance-Criteria`.

---

## 2. High-Level Functional & Performance Requirements (`HLR-###`)

### HLR-001: <Short Descriptive Title>

- **Traces-To**: SYS-REQ-001
- **Category**: Functional | Performance | Interface | Mode-Control
- **DAL** *(optional)*: `<N/A or A–E>`
- **Verification-Method**: Test
- **Status**: DRAFT
- **Statement**: When in `NOMINAL` mode, the software shall `<behavior>` within `<bound + unit>`.
- **Inputs**: `<Signal/message names, types, valid ranges, units>`
- **Outputs**: `<Signal/message names, types, valid ranges, units>`
- **Acceptance-Criteria**: `<Exact quantitative pass/fail threshold for ST-###>`

---

## 3. Software Safety Requirements (`SSR-###`) *(Optional — High-Assurance / Aerospace Overlay)*

*(Omit this section for non-safety-critical `Standard` projects.)*

### SSR-001: <Short Safety Requirement Title>

- **Traces-To**: SYS-REQ-002
- **Mitigates**: HAZ-001
- **DAL** *(optional)*: `<N/A or A–E>`
- **Verification-Method**: Test
- **Status**: DRAFT
- **Statement**: If `<fault or hazardous input condition>` persists for `<debounce count or time>`, the software shall transition to `SAFE` mode within `<bound>` ms and latch fault code `<FAULT_ID>`.
- **Acceptance-Criteria**: `<Exact pass/fail verification criterion under fault injection for ST-###>`

---

## 4. Non-Functional Budgets (Timing, Memory, Reliability)

| Budget Category | Requirement ID | Target Ceiling | Margin | Verification Method |
| :--- | :--- | :--- | :--- | :--- |
| Frame / Control Period | `HLR-001` | `<e.g., 10 ms>` | `>= 25% WCET` | Analysis + Test |
| Static RAM Usage | `HLR-002` | `<e.g., 128 KiB>` | `>= 20%` | Analysis |
| Max Stack Depth | `HLR-002` | `<e.g., 8 KiB>` | `>= 30%` | Analysis |

---

## 5. SwRR Sign-Off Checklist

- [ ] 100% of software-allocated `SYS-REQ-###` trace forward to >= 1 `HLR`/`SSR`
- [ ] 0 orphan `HLR`/`SSR` (every item traces backward to `SYS-REQ`/`HAZ`)
- [ ] All safety requirements cross-checked against `03-derisk-and-hazard-plan.md`
- [ ] `rtm.csv` populated with `SYS-REQ` <-> `HLR`/`SSR` rows
- [ ] Approved by: `<Name / Role / Date>`
