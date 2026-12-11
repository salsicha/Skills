# Timeline Plan, Work Breakdown & Milestones

- **Document ID**: `TIMELINE-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED`
- **Schedule Reserve (Buffer)**: `<e.g., 20% engineering + 15% V&V contingency>`

---

## 1. Master V-Model Milestones (`MS-###`)

### MS-001: System Requirements Review (SRR)
- **Traces-To**: SYS-REQ-001
- **Target-Date**: `<YYYY-MM-DD>`
- **Status**: PLANNED | IN_PROGRESS | PASSED | SLIPPED
- **Exit-Gate**: `01-conops-and-system-reqs.md` approved and tagged.

### MS-002: Software Requirements Review (SwRR)
- **Traces-To**: HLR-001, SSR-001
- **Target-Date**: `<YYYY-MM-DD>`
- **Depends-On**: MS-001
- **Status**: PLANNED
- **Exit-Gate**: `02-software-requirements-spec.md` and initial `rtm.csv` approved.

### MS-003: Preliminary Design Review (PDR)
- **Traces-To**: ARCH-001, ICD-001, RSK-001
- **Target-Date**: `<YYYY-MM-DD>`
- **Depends-On**: MS-002
- **Status**: PLANNED
- **Exit-Gate**: Critical `SPIKE-###` complete; `03-derisk-and-hazard-plan.md` & `04-architecture-and-icd.md` approved.

### MS-004: Critical Design Review (CDR)
- **Traces-To**: LLR-001, DES-001, GUIDE-001
- **Target-Date**: `<YYYY-MM-DD>`
- **Depends-On**: MS-003
- **Status**: PLANNED
- **Exit-Gate**: `05-technical-guide.md` & `07-detailed-design-spec.md` approved; tickets ready.

### MS-005: Test Readiness Review (TRR)
- **Traces-To**: UT-001, IT-001
- **Target-Date**: `<YYYY-MM-DD>`
- **Depends-On**: MS-004
- **Status**: PLANNED
- **Exit-Gate**: Implementation complete, `UT`/`IT` passing, structural coverage met, formal `ST`/`AT` procedures locked.

### MS-006: FCA / PCA / Release Readiness Review (RRR)
- **Traces-To**: ST-001, AT-001, VR-001
- **Target-Date**: `<YYYY-MM-DD>`
- **Depends-On**: MS-005
- **Status**: PLANNED
- **Exit-Gate**: 100% `ST`/`AT` passed, `verify_traceability.py --strict --require-verified` passes, `09-verification-report.md` signed.

---

## 2. Work Breakdown Structure (WBS) & Critical Path

| WBS | Work Package | Milestone | Tickets | Effort Est. | Dependencies | Critical Path? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `1.0` | Requirements & Safety Baseline | `MS-002` | `TKT-001` | `<Xd>` | — | Yes |
| `2.0` | De-Risk Spikes & Architecture | `MS-003` | `TKT-002` | `<Xd>` | `1.0` | Yes |
| `3.0` | Technical Guide & Detailed Design | `MS-004` | `TKT-003` | `<Xd>` | `2.0` | Yes |
| `4.0` | Component Implementation | `MS-005` | `TKT-004..` | `<Xd>` | `3.0` | Yes |
| `5.0` | Unit & Integration Verification | `MS-005` | `TKT-010..` | `<Xd>` | `4.0` | Yes |
| `6.0` | System Verification, Validation & Audit | `MS-006` | `TKT-020..` | `<Xd>` | `5.0` | Yes |

> **Scheduling Tip**: Size dedicated Verification & Validation time to match
> system criticality (e.g., 25%–35% for typical `Standard` projects; 40%–60% is
> common if targeting aerospace safety-critical DAL A–C programs).

---

## 3. Dependency Flow & Schedule Tracking

```mermaid
flowchart LR
    MS1["MS-001: SRR"] --> MS2["MS-002: SwRR"]
    MS2 --> MS3["MS-003: PDR + Spikes"]
    MS3 --> MS4["MS-004: CDR + Guide"]
    MS4 --> MS5["MS-005: Impl + UT/IT + TRR"]
    MS5 --> MS6["MS-006: ST/AT + FCA/PCA/RRR"]
```

### Progress & Earned Value Log

| Review Date | Planned Tickets Closed | Actual Tickets Closed | Schedule Variance | Top Blocker / Mitigation |
| :--- | :--- | :--- | :--- | :--- |
| `<YYYY-MM-DD>` | `0` | `0` | `0` | `<notes>` |
