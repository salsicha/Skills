# Concept of Operations (ConOps) & System Requirements

- **Document ID**: `CONOPS-SYS-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (SRR)`
- **Assurance Profile** *(optional DAL)*: `Standard` *(or `DAL A–E`)*

---

## 1. Mission Profile & Operational Concept

Describe the operational mission, primary actors/operators, external interfaces,
environmental envelope (temperature, radiation, latency, bandwidth, power), and
mission success criteria.

---

## 2. Operational Modes & Transitions

| Mode | Purpose | Allowed Transitions | Safety Invariants |
| :--- | :--- | :--- | :--- |
| `INIT` | Boot, Built-In Test (BIT), static allocation | -> `NOMINAL`, -> `SAFE` | Actuators inhibited until BIT passes |
| `NOMINAL` | Primary mission execution | -> `DEGRADED`, -> `SAFE`, -> `MAINTENANCE` | All safety watchdogs active |
| `DEGRADED` | Fault-tolerant reduced capability | -> `NOMINAL` (on verified recovery), -> `SAFE` | Failed channel isolated |
| `SAFE` | Fail-safe / abort state | -> `MAINTENANCE` (ground/authorized reset only) | Hazardous outputs locked safe |
| `MAINTENANCE` | Ground diagnostics / software update | -> `INIT` | Hardware interlock engaged |

---

## 3. System Requirements (`SYS-REQ-###`)

> Every requirement MUST use unambiguous **"shall"** phrasing, specify physical
> units and tolerances, and declare a Verification Method (`Test`, `Analysis`,
> `Inspection`, or `Demonstration`).

### SYS-REQ-001: <Short Descriptive Title>

- **Traces-To**: MISSION-GOAL-01
- **Category**: Functional | Performance | Interface | Reliability | Security | Safety
- **DAL** *(optional)*: `<N/A or A–E>`
- **Allocated-To**: Software | Hardware | System
- **Verification-Method**: Test | Analysis | Inspection | Demonstration
- **Status**: DRAFT
- **Statement**: The system shall `<observable, verifiable behavior>` within `<quantitative bound + unit>` under `<operating condition>`.
- **Acceptance-Criteria**: `<Exact measurable pass/fail condition for AT-###>`.
- **Rationale**: `<Why this requirement exists>`.

### SYS-REQ-002: <Fault-Handling / Degraded-Mode / Safety Requirement Title>

- **Traces-To**: MISSION-GOAL-02
- **Category**: Reliability | Safety
- **DAL** *(optional)*: `<N/A or A–E>`
- **Allocated-To**: Software
- **Verification-Method**: Test
- **Status**: DRAFT
- **Statement**: Upon detecting `<hazardous condition>`, the system shall enter `SAFE` mode within `<time bound>` ms and inhibit `<hazardous output>`.
- **Acceptance-Criteria**: `<Exact measurable pass/fail condition for AT-###>`.
- **Rationale**: `<Safety justification>`.

---

## 4. SRR Sign-Off Checklist

- [ ] All operational modes and transitions defined
- [ ] All external system boundaries and physical units identified
- [ ] Every `SYS-REQ-###` is atomic, unambiguous, measurable, and verifiable
- [ ] Zero conflicting system requirements
- [ ] Approved by: `<Name / Role / Date>`
