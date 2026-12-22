# Concept of Operations (ConOps) & System Requirements

- **Document ID**: `CONOPS-SYS-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (SRR)`
- **Rigor Tier**: `Standard` | `High-Criticality`

---

## 1. Operational Concept & Context

Describe the core purpose, primary users/operators, external systems,
operating environment, throughput/latency/resource envelope, and success
criteria.

---

## 2. Operational Modes & Lifecycle States

| Mode | Purpose | Allowed Transitions | Key Invariants |
| :--- | :--- | :--- | :--- |
| `INIT` | Startup, config validation, self-check | -> `NOMINAL`, -> `SAFE` | Reject traffic/commands until config & health checks pass |
| `NOMINAL` | Primary operation | -> `DEGRADED`, -> `SAFE`, -> `MAINTENANCE` | All monitors and timeouts active |
| `DEGRADED` | Fault-tolerant reduced capability | -> `NOMINAL` (verified recovery), -> `SAFE` | Failing dependency isolated |
| `SAFE` | Fail-safe / halted state | -> `MAINTENANCE` (authorized reset) | Side-effecting actions locked safe |
| `MAINTENANCE` | Diagnostics, migrations, upgrades | -> `INIT` | Explicit maintenance guard active |

---

## 3. System Requirements (`SYS-REQ-###`)

> Every requirement MUST use unambiguous **"shall"** phrasing, specify exact
> units and tolerances, and declare a Verification Method (`Test`, `Analysis`,
> `Inspection`, or `Demonstration`).

### SYS-REQ-001: <Short Descriptive Title>

- **Traces-To**: GOAL-01
- **Category**: Functional | Performance | Interface | Reliability | Security
- **Allocated-To**: Software | Hardware | System
- **Verification-Method**: Test | Analysis | Inspection | Demonstration
- **Status**: DRAFT
- **Statement**: The system shall `<observable, verifiable behavior>` within `<quantitative bound + unit>` under `<operating condition>`.
- **Acceptance-Criteria**: `<Exact measurable pass/fail condition for AT-###>`.
- **Rationale**: `<Why this requirement exists>`.

### SYS-REQ-002: <Fault-Handling / Degraded-Mode Requirement Title>

- **Traces-To**: GOAL-02
- **Category**: Reliability | Security
- **Allocated-To**: Software
- **Verification-Method**: Test
- **Status**: DRAFT
- **Statement**: Upon detecting `<failure condition>`, the system shall enter `DEGRADED` or `SAFE` mode within `<time bound>` ms and prevent `<corrupt/unsafe outcome>`.
- **Acceptance-Criteria**: `<Exact measurable pass/fail condition for AT-###>`.
- **Rationale**: `<Reliability / failure-isolation justification>`.

---

## 4. SRR Sign-Off Checklist

- [ ] Requirements Review Checklist passed (`engineering-and-review-standards.md`)
- [ ] All operational modes and failure/recovery transitions defined
- [ ] All external system boundaries and units identified
- [ ] Zero conflicting or ambiguous system requirements
- [ ] Approved by: `<Name / Role / Date>`
