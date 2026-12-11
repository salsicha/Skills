# Software Project Plan & Assurance Baseline (PSAC / SDP)

- **Project Name**: `<project-name>`
- **Document Version**: `0.1.0`
- **Baseline Tag**: `baseline-init-v0.1`
- **Date**: `<YYYY-MM-DD>`
- **Owner / Chief Engineer**: `<name>`
- **Safety / Assurance Authority**: `<name>`

---

## 1. System Overview & Mission Scope

Briefly describe the system, operational environment, target hardware/runtime,
and explicit in-scope vs. out-of-scope boundaries.

---

## 2. Criticality Classification & Standards Tailoring

- **Assigned Criticality**: `DAL A` | `DAL B` | `DAL C` | `DAL D` | `DAL E`
- **Equivalent Classification**: `<NASA Class A–D / ECSS Cat A–D / N/A>`
- **Applicable Standards**:
  - [ ] RTCA DO-178C / EUROCAE ED-12C
  - [ ] SAE ARP4754A/B & ARP4761
  - [ ] NASA NPR 7150.2 / JPL Power of 10
  - [ ] ECSS-E-ST-40C
  - [ ] Coding Standard: `<MISRA C:2023 / MISRA C++:2023 / JSF AV / Strict Rust / Custom>`
- **Structural Coverage Target**: `<100% Statement + Decision + MC/DC + Data/Control Coupling>`
- **Verification Independence**: `<Full Independence (DAL A/B) | Peer Review (DAL C–E)>`

### Tailoring Deviations (if any)

| Deviation ID | Standard Clause | Tailored Behavior | Safety Justification | Approved By |
| :--- | :--- | :--- | :--- | :--- |
| `TAIL-001` | `<clause>` | `<deviation>` | `<rationale>` | `<approver>` |

---

## 3. Configuration Management & Change Control Policy

- **Repository**: `<repo-url>`
- **Protected Branches**: `main` (release baselines), `release/*`
- **Baseline Naming**: `baseline-<gate>-v<major>.<minor>` (e.g., `baseline-pdr-v1.0`)
- **Ticket System**: `<Repo-native tickets/ | GitHub Issues | Jira | Hybrid>`
- **Commit Trailer Requirement**: Every commit references `Ticket: TKT-###` and `Traces-To: <IDs>`.
- **Mandatory Automated Gates**:
  1. Build with warnings-as-errors
  2. Static analysis & coding-standard checks
  3. Unit / Integration / System / Acceptance test suites + coverage threshold
  4. `verify_traceability.py --root . --strict`

---

## 4. Required V-Model Milestone Gates

| Gate | Phase | Required Approvers | Exit Artifact |
| :--- | :--- | :--- | :--- |
| `SRR` | Phase 1 | Stakeholder, Systems Lead | `01-conops-and-system-reqs.md` |
| `SwRR` | Phase 2 | SW Lead, Safety Lead | `02-software-requirements-spec.md`, `rtm.csv` |
| `PDR` | Phase 4 | Chief Architect, Safety Lead | `03-derisk-and-hazard-plan.md`, `04-architecture-and-icd.md` |
| `CDR` | Phase 7 | SW Lead, Independent Verifier | `05-technical-guide.md`, `06-timeline-and-milestones.md`, `07-detailed-design-spec.md` |
| `TRR` | Phase 10 | Verification Lead, QA | `08-verification-plan.md`, integration `VR-###` |
| `FCA/PCA/RRR` | Phase 12 | Chief Engineer, QA, Safety | `09-verification-report.md`, final `rtm.csv`, signed audit |
