# Software Requirements Specification (SRS — HLR & Optional SSR)

- **Document ID**: `SRS-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (SwRR)`
- **Parent Baseline**: `01-conops-and-system-reqs.md` (`baseline-srr-v1.0`)

---

## 1. Requirements Quality Rules

Every High-Level Requirement (`HLR-###`) and Critical/Safety Requirement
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
- **Verification-Method**: Test
- **Status**: DRAFT
- **Statement**: When in `NOMINAL` mode, the software shall `<behavior>` within `<bound + unit>`.
- **Inputs**: `<Signal/payload names, types, valid ranges, units>`
- **Outputs**: `<Signal/payload names, types, valid ranges, units>`
- **Acceptance-Criteria**: `<Exact quantitative pass/fail threshold for ST-###>`

---

## 3. Critical Fault-Handling / Safety Requirements (`SSR-###`) *(Optional — High-Criticality)*

*(Omit this section if not needed for a `Standard` project.)*

### SSR-001: <Short Critical Requirement Title>

- **Traces-To**: SYS-REQ-002
- **Mitigates**: HAZ-001
- **Verification-Method**: Test
- **Status**: DRAFT
- **Statement**: If `<fault condition>` persists for `<threshold>`, the software shall transition to `SAFE` mode within `<bound>` ms and record fault code `<FAULT_ID>`.
- **Acceptance-Criteria**: `<Exact pass/fail verification criterion under fault injection for ST-###>`

---

## 4. Non-Functional Budgets (Latency, Memory, Throughput)

| Budget Category | Requirement ID | Target Ceiling | Margin | Verification Method |
| :--- | :--- | :--- | :--- | :--- |
| Request / Cycle Latency | `HLR-001` | `<e.g., 50 ms p99>` | `>= 25%` | Analysis + Test |
| Memory Ceiling | `HLR-002` | `<e.g., 256 MiB>` | `>= 20%` | Test + Analysis |

---

## 5. SwRR Sign-Off Checklist

- [ ] Requirements Review Checklist passed (`engineering-and-review-standards.md`)
- [ ] 100% of software-allocated `SYS-REQ-###` trace forward to >= 1 `HLR`/`SSR`
- [ ] 0 orphan `HLR`/`SSR` (every item traces backward to `SYS-REQ`/`HAZ`)
- [ ] `rtm.csv` populated with `SYS-REQ` <-> `HLR`/`SSR` rows
- [ ] Approved by: `<Name / Role / Date>`
