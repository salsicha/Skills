# TKT-001: <Short Imperative Ticket Title>

- **Type**: FEATURE | DESIGN | SPIKE | VERIFICATION | DEFECT/PR | CHANGE_REQUEST
- **Status**: BACKLOG | READY | IN_PROGRESS | IN_REVIEW | VERIFIED | CLOSED
- **Priority**: P0-CRITICAL | P1-HIGH | P2-MEDIUM | P3-LOW
- **DAL** *(optional)*: `<N/A or A–E>`
- **Milestone**: MS-004
- **Owner**: `<assignee>`
- **Reviewer**: `<reviewer (independent from Owner under High-Assurance / DAL A–B)>`
- **Traces-To**: HLR-001, ARCH-001, LLR-001
- **Depends-On**: `<NONE or TKT-###>`
- **External-Tracker-Ref**: `<Optional: GitHub #12 / JIRA-123>`

---

## 1. Objective & Scope

Concise description of the work required, referencing exact specification
sections (`HLR`, `ARCH`, `ICD`, `LLR`, `DES`, or `RSK`).

---

## 2. Definition of Ready (DoR)

- [ ] Parent requirements (`HLR`/`SSR`/`LLR`/`ARCH`) are baselined
- [ ] `RFC-###` created, socialized, and aligned before creating a branch or committing
- [ ] All blocking `Depends-On` tickets are `VERIFIED` or `CLOSED`
- [ ] Verification criteria (`UT`/`IT`/`ST`/`AT` IDs) are defined
- [ ] Safety impact assessed (if Change Request or Defect/PR)

---

## 3. Implementation & Change Impact Notes

- **Target Files**: `src/...`, `tests/...`, `docs/v-model/...`
- **Derived Requirements Added**: `<NONE or DER-### with Safety Impact>`
- **Regression Scope**: `<UT/IT/ST/AT IDs that must re-execute>`

---

## 4. Definition of Done (DoD) & Verification Evidence

- [ ] Code/artifact conforms to `05-technical-guide.md`
- [ ] All modified `src/` and `tests/` carry valid `@trace` tags
- [ ] Lint / static analysis checks pass
- [ ] Peer review completed *(independent reviewer if required by profile)* (Reviewer: `<name>`, Date: `<date>`)
- [ ] Required tests executed and passing (`Verifies`: `UT-001`)
- [ ] Test coverage meets the target in `00-project-plan.md`
- [ ] `rtm.csv` and `09-verification-report.md` updated
- [ ] `verify_traceability.py --root . --strict` exits `0`

### Recorded Evidence
- **Commit(s)**: `<git sha>`
- **Verification-Result**: `VR-001` (`PASS`)
- **Closed-Date**: `<YYYY-MM-DD>`

---

<!--
When creating `tickets/BACKLOG.md`, maintain an index table like:

| Ticket | Type | Milestone | Traces-To | Depends-On | Status | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [TKT-001](./TKT-001-slug.md) | FEATURE | MS-005 | HLR-001, LLR-001 | — | READY | — |
-->
