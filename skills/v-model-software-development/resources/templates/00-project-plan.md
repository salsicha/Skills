# Software Project Plan & Baseline Configuration

- **Project Name**: `<project-name>`
- **Document Version**: `0.1.0`
- **Baseline Tag**: `baseline-init-v0.1`
- **Date**: `<YYYY-MM-DD>`
- **Owner / Tech Lead**: `<name>`
- **Safety / Assurance Authority** *(optional)*: `<name or N/A>`

---

## 1. System Overview & Mission Scope

Briefly describe the system, operational environment, target hardware/runtime,
and explicit in-scope vs. out-of-scope boundaries.

---

## 2. Assurance Profile & Optional Standards Overlay

- **Assurance Profile**: `Standard` *(default)* | `High-Assurance` | `Aerospace Overlay`
- **Coverage Target**: `<e.g., 100% requirement verification + >= 90% line/branch coverage>`
- **Review Policy**: `<Peer review (Standard) | Independent review & verification (High-Assurance / DAL A–B)>`
- **Criticality / DAL** *(optional — Aerospace Overlay only)*: `<N/A | DAL A–E | NASA Class A–D | ECSS Cat A–D>`
- **Optional External Standards** *(check only if explicitly applicable)*:
  - [ ] None — Standard V-Model (default)
  - [ ] RTCA DO-178C / EUROCAE ED-12C (PSAC / SDP crosswalk)
  - [ ] SAE ARP4754A/B & ARP4761
  - [ ] NASA NPR 7150.2 / JPL Power of 10
  - [ ] ECSS-E-ST-40C
  - [ ] Coding Standard: `<Idiomatic project style | MISRA C/C++ | JSF AV | Custom>`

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
- **Pre-Branch RFC Policy**: Create and socialize an `RFC-###` (`docs/v-model/rfcs/`) before creating a branch and committing changes.
- **Commit Trailer Requirement**: Every commit references `RFC: RFC-###`, `Ticket: TKT-###`, and `Traces-To: <IDs>`.
- **Mandatory Automated Gates**:
  1. Build with warnings-as-errors
  2. Static analysis & coding-standard checks
  3. Unit / Integration / System / Acceptance test suites + coverage threshold
  4. `verify_traceability.py --root . --strict` *(append `--safety-critical` for High-Assurance / Aerospace Overlay)*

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
