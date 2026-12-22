# Software Project Plan & Baseline Configuration

- **Project Name**: `<project-name>`
- **Document Version**: `0.1.0`
- **Baseline Tag**: `baseline-init-v0.1`
- **Date**: `<YYYY-MM-DD>`
- **Owner / Tech Lead**: `<name>`
- **Quality / Verification Lead**: `<name>`

---

## 1. System Overview & Scope

Briefly describe the system, target runtime/platform, operational environment,
and explicit in-scope vs. out-of-scope boundaries.

---

## 2. Rigor Tier & Quality Targets

- **Rigor Tier**: `Standard` *(default)* | `High-Criticality`
- **Coverage Target**: `<e.g., 100% requirement verification + >= 90% line / >= 85% branch coverage>`
- **Review Policy**: `<Structured peer review (Standard) | Independent reviewer & verifier (High-Criticality)>`
- **Coding Standard**: `<Idiomatic project style / strict static profile — see 05-technical-guide.md>`
- **Built-Artifact Verification Environment**: `<Staging / Container / Target-representative environment>`

### Approved Process Tailoring / Deviations (if any)

| Deviation ID | Plan / Guide Item | Tailored Behavior | Rationale | Approved By |
| :--- | :--- | :--- | :--- | :--- |
| `TAIL-001` | `<item>` | `<deviation>` | `<rationale>` | `<approver>` |

---

## 3. Configuration Management, RFC & Change Control Policy

- **Repository**: `<repo-url>`
- **Protected Branches**: `main` (release baselines), `release/*`
- **Baseline Naming**: `baseline-<gate>-v<major>.<minor>` (e.g., `baseline-pdr-v1.0`)
- **Ticket System**: `<Repo-native tickets/ | GitHub Issues | Jira | Linear | Hybrid>`
- **Pre-Branch RFC Policy**: Create and socialize an `RFC-###` (`docs/v-model/rfcs/`) before creating a branch and committing changes.
- **Commit Trailer Requirement**: Every commit references `RFC: RFC-###`, `Ticket: TKT-###`, and `Traces-To: <IDs>`.
- **Mandatory Automated Gates**:
  1. Clean build with warnings addressed (warnings-as-errors)
  2. Static analysis, lint, formatting, and `config/` schema validation
  3. Unit, integration, system, and acceptance test suites + coverage threshold
  4. `verify_traceability.py --root . --strict`

---

## 4. Planned V-Model Milestone Gates

| Gate | Phase | Required Approvers | Exit Artifact |
| :--- | :--- | :--- | :--- |
| `SRR` | Phase 1 | Stakeholder, Tech Lead | `01-conops-and-system-reqs.md` |
| `SwRR` | Phase 2 | Tech Lead, Reviewer | `02-software-requirements-spec.md`, `rtm.csv` |
| `PDR` | Phase 4 | Architect, Tech Lead | `03-derisk-and-hazard-plan.md`, `04-architecture-and-icd.md` |
| `CDR` | Phase 7 | Tech Lead, Verifier | `05-technical-guide.md`, `06-timeline-and-milestones.md`, `07-detailed-design-spec.md` |
| `TRR` | Phase 10 | Verification Lead | `08-verification-plan.md`, integration `VR-###` |
| `FCA / PCA / Release` | Phase 12 | Tech Lead, Verification Lead | `09-verification-report.md` (with Product + Env manifests & Process Assurance), final `rtm.csv` |
