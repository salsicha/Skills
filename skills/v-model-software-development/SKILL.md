---
name: v-model-software-development
description: >-
  End-to-end V-Model software development lifecycle skill covering requirements
  planning, de-risk planning, architecture and ICD design, technical guide
  creation, timeline and milestone planning, issue ticket creation and tracking,
  detailed design, traceable implementation, and full Verification & Validation
  (V&V) with 100% bidirectional traceability across all code and artifacts.
  Designed to stay structurally compatible with aerospace and safety-critical
  standards (DO-178C, ARP4754A, NASA NPR 7150.2, ECSS-E-ST-40C) via an opt-in
  overlay without enforcing regulatory overhead on standard projects. Use when
  planning, building, verifying, or auditing software with V-Model rigor and
  strict requirement-to-code-to-test traceability.
---

# V-Model Software Development

Execute disciplined, end-to-end **V-Model software engineering** where every
artifact, issue ticket, production source module, test case, and verification
record is **100% bidirectionally traceable** back to baselined requirements and
validated against user/stakeholder intent.

**Standards-Compatible, Not Regulation-Heavy by Default**: This skill does
**not** enforce aerospace regulations on ordinary projects. Its artifact layout,
ID taxonomy, gate structure, and traceability matrix are natively compatible
with aerospace and safety-critical standards (**DO-178C / ED-12C**,
**ARP4754A/B**, **NASA NPR 7150.2**, **ECSS-E-ST-40C**) so you can opt into
regulatory rigor cleanly whenever a project calls for it — without reorganizing
the repo later.

---

## Assurance Profiles (Select in Phase 0)

Pick the lightest profile that fits the system:

| Profile | When to Use | What It Activates |
| :--- | :--- | :--- |
| **`Standard` (default)** | General software needing high reliability, full V&V, and complete traceability | All core V-Model phases, risk register & quarantined de-risk spikes, ICDs, technical guide, timeline, tickets, requirements-based V&V, peer review, and 100% bidirectional traceability. **No regulatory paperwork required.** |
| **`High-Assurance` (opt-in)** | Mission-critical, security-sensitive, hardware-controlling, or regulated systems | Adds optional `HAZ-###` hazard entries, `SSR-###` safety/critical requirements, derived-requirement impact assessments, stricter branch coverage, and independent review on critical components. |
| **`Aerospace Overlay` (opt-in)** | Projects targeting aerospace/safety-critical compliance (only when explicitly requested) | Maps the same artifacts onto DO-178C / ARP4754A / NASA NPR 7150.2 / ECSS-E-ST-40C, DAL A–E (or NASA Class A–D) tailoring, strict independence, structural coverage targets (up to MC/DC), coding subsets (e.g., MISRA / Power of 10), and DO-330 tool tracking. |

---

## Core V-Model Invariants

Enforce these principles across all profiles:

1. **No Code Without Baselined Requirements & Design**: Write production code
   (`src/`) only against defined upstream requirements (`SYS-REQ` -> `HLR` ->
   `ARCH` -> `LLR`/`DES`) and an active ticket (`TKT-###`).
2. **100% Bidirectional Traceability**: Every artifact traces **backward** to
   its parent rationale (preventing gold-plating and dead/unexplained code) and
   **forward** to its decomposition, implementation, and verification evidence
   (preventing missed requirements or untested behavior). Run
   [`scripts/verify_traceability.py`](./scripts/verify_traceability.py) at
   milestone gates.
3. **Flag Derived Requirements Explicitly**: Any requirement introduced during
   architecture or detailed design (`DER-###`) that does not come straight from
   a parent `HLR`/`SYS-REQ` must be labeled `DER-###` with rationale *(and a
   formal Safety Impact Assessment when using the `High-Assurance` or
   `Aerospace Overlay` profile)*.
4. **Quarantine De-Risk Spikes**: Exploratory prototypes (`SPIKE-###`) live in
   `spikes/` only. Never ship spike code directly in `src/`; distill findings
   into `ADR`/`ARCH`/`LLR` and re-implement cleanly under traceability and test
   controls.
5. **Keep Verification and Validation Distinct**:
   - **Verification** (*"Did we build the system right?"*): Prove each right-leg
     level satisfies its paired left-leg spec (`UT` -> `LLR`, `IT` ->
     `ARCH`/`ICD`, `ST` -> `HLR`).
   - **Validation** (*"Did we build the right system?"*): Prove the finished
     system satisfies stakeholder goals and operational scenarios (`AT` ->
     `SYS-REQ` / `ConOps`).
6. **Review Proportional to Risk**: Review designs, code, and tests via peer
   review in `Standard` mode. Use independent review/verification (distinct
   person or separate clean-context agent pass) when opted into `High-Assurance`
   or `Aerospace Overlay`.
7. **Create and Socialize an RFC Before Branching or Committing**: Before
   creating a git branch and committing changes, author an `RFC-###`
   (`docs/v-model/rfcs/RFC-###-<slug>.md` using
   [`resources/templates/12-rfc.md`](./resources/templates/12-rfc.md)) covering
   scope, traced IDs, approach, alternatives, risks, and verification plan, and
   **socialize it** with stakeholders/reviewers until aligned.

---

## V-Model Lifecycle Map & Gate Architecture

```text
LEFT LEG (Definition & Decomposition)                   RIGHT LEG (Verification & Validation)

[Phase 1] ConOps & System Reqs (SYS-REQ) <====AT=====> [Phase 12] Acceptance Validation (AT, VR)
    |  Gate: SRR                                           ^  Gate: FCA / PCA / Release
    v                                                      |
[Phase 2] Software Requirements (HLR*) <======ST=====> [Phase 11] System Verification (ST, VR)
    |  Gate: SwRR                                          ^  Gate: TRR (before formal ST/AT)
    v                                                      |
[Phase 3] De-Risk Plan & Spikes (RSK, SPIKE, HAZ*)         |
    |                                                      |
    v                                                      |
[Phase 4] Architecture & ICD (ARCH, ICD, ADR) <=IT===> [Phase 10] Integration Verification (IT, VR)
    |  Gate: PDR                                           ^
    v                                                      |
[Phase 5] Technical Guide (GUIDE)                          |
    |                                                      |
    v                                                      |
[Phase 6] Timeline & Issue Tracking (MS, TKT)              |
    |                                                      |
    v                                                      |
[Phase 7] Detailed Design & LLRs (LLR, DES, DER)<=UT=> [Phase 9]  Unit Verification & Coverage (UT, VR)
    |  Gate: CDR                                           ^
    +-----------------------> [Phase 8] Implementation (SRC) ---+
                                     (APEX)

* Optional safety-critical extensions: SSR-### (Phase 2) and HAZ-### (Phase 3).
```

---

## Workspace Layout Convention

Create and maintain this canonical layout inside the target project repository:

```text
<project-root>/
├── docs/
│   └── v-model/
│       ├── 00-project-plan.md                 # Scope, assurance profile, CM & review policy
│       ├── 01-conops-and-system-reqs.md       # SYS-REQ-###
│       ├── 02-software-requirements-spec.md   # HLR-### (and optional SSR-###)
│       ├── 03-derisk-and-hazard-plan.md       # RSK-###, SPIKE-### (and optional HAZ-###)
│       ├── 04-architecture-and-icd.md         # ARCH-###, ICD-###, ADR-###
│       ├── 05-technical-guide.md              # GUIDE-### (toolchain, conventions, build, test, CI)
│       ├── 06-timeline-and-milestones.md      # MS-###, WBS, critical path, tracking
│       ├── 07-detailed-design-spec.md         # LLR-###, DES-###, DER-###
│       ├── 08-verification-plan.md            # V&V plan & test specs (UT/IT/ST/AT-###)
│       ├── 09-verification-report.md          # VR-###, coverage, static checks, summary
│       ├── rfcs/                              # RFC-### proposals socialized before branching
│       └── rtm.csv                            # Master Bidirectional Traceability Matrix
├── tickets/
│   ├── BACKLOG.md                             # Index of all TKT-### items and statuses
│   └── TKT-001-<slug>.md                      # Traceable issue tickets (or synced with tracker)
├── spikes/                                    # Quarantined de-risk prototypes (never shipped)
├── src/                                       # Production code with @trace annotations
└── tests/
    ├── unit/                                  # UT-### tests tracing to LLR-###
    ├── integration/                           # IT-### tests tracing to ARCH-### / ICD-###
    ├── system/                                # ST-### tests tracing to HLR-### (and optional SSR-###)
    └── acceptance/                            # AT-### tests tracing to SYS-REQ-###
```

---

## Step-by-Step Execution Procedure

Read the detailed reference guides on demand as needed:

- **Detailed Phase Entry/Exit Criteria & Gate Reviews**:
  [`references/v-model-lifecycle.md`](./references/v-model-lifecycle.md)
- **Traceability IDs, Annotations & RTM Schema**:
  [`references/traceability-schema.md`](./references/traceability-schema.md)
- **V&V Methods, Coverage & Review Independence**:
  [`references/verification-and-validation.md`](./references/verification-and-validation.md)
- **Optional Aerospace & Safety-Critical Overlay (load only if requested)**:
  [`references/aerospace-compliance.md`](./references/aerospace-compliance.md)

### Phase 0: Project Initialization & Assurance Profile

1. Confirm with the user (defaulting to **`Standard`** unless they specify
   otherwise):
   - System purpose, target platform/runtime, and key constraints.
   - Assurance Profile: `Standard` (default), `High-Assurance`, or
     `Aerospace Overlay` (only load
     [`references/aerospace-compliance.md`](./references/aerospace-compliance.md)
     if the user explicitly wants aerospace/safety-critical regulatory rules).
   - Issue tracker mode: repo-native `tickets/` markdown files, GitHub Issues,
     Jira/Linear, or synced hybrid.
   - Gate cadence (lightweight sign-offs vs. formal milestone review boards; on
     small projects, adjacent gates such as `SRR`+`SwRR` or `PDR`+`CDR` may be
     combined if recorded in `00-project-plan.md`).
2. Scaffold the workspace directories (`docs/v-model/`, `tickets/`, `spikes/`,
   `src/`, `tests/{unit,integration,system,acceptance}`).
3. Initialize `docs/v-model/00-project-plan.md` from
   [`resources/templates/00-project-plan.md`](./resources/templates/00-project-plan.md)
   recording the chosen assurance profile, branching/review policy, coverage
   target, and baseline naming.
4. Initialize `docs/v-model/rtm.csv` from
   [`resources/templates/11-rtm.csv`](./resources/templates/11-rtm.csv).

### Phase 1: Concept of Operations & System Requirements (`SYS-REQ-###`)

1. Author `docs/v-model/01-conops-and-system-reqs.md` using
   [`resources/templates/01-conops-and-system-requirements.md`](./resources/templates/01-conops-and-system-requirements.md).
2. Capture operational scenarios, modes/lifecycle states, actors, external
   interfaces, key performance/resource budgets, and constraints.
3. Write numbered `SYS-REQ-###` statements using unambiguous **"shall"**
   language, measurable acceptance criteria, and an assigned Verification Method
   (`Test`, `Analysis`, `Inspection`, or `Demonstration`).
4. **Gate — SRR (System Requirements Review)**: Confirm completeness, clarity,
   testability, and stakeholder alignment.

### Phase 2: Software Requirements Planning & Specification (`HLR-###`, optional `SSR-###`)

1. Author `docs/v-model/02-software-requirements-spec.md` using
   [`resources/templates/02-software-requirements-spec.md`](./resources/templates/02-software-requirements-spec.md).
2. Decompose every software-allocated `SYS-REQ-###` into atomic High-Level
   Requirements (`HLR-###`). Add Software Safety Requirements (`SSR-###`) if
   the project has safety-critical requirements.
3. Include on every `HLR` (and optional `SSR`):
   - `Traces-To`: parent `SYS-REQ-###` (and `HAZ-###`, if applicable)
   - `Verification-Method`: `Test` | `Analysis` | `Inspection` | `Demonstration`
   - `Acceptance-Criteria`: measurable pass/fail thresholds (units, tolerances,
     latency/error bounds)
   - *(Optional, aerospace/safety overlay)*: criticality / `DAL` field
4. Update `docs/v-model/rtm.csv` with all `SYS-REQ` -> `HLR` mappings.
5. **Gate — SwRR (Software Requirements Review)**: Confirm zero orphan HLRs,
   zero unallocated `SYS-REQ`s, and testable requirement phrasing.

### Phase 3: De-Risk Planning & Technical Spikes (`RSK-###`, `SPIKE-###`, optional `HAZ-###`)

1. Author `docs/v-model/03-derisk-and-hazard-plan.md` using
   [`resources/templates/03-derisk-and-hazard-plan.md`](./resources/templates/03-derisk-and-hazard-plan.md).
2. Build the Technical & Program Risk Register (`RSK-###`): likelihood, impact,
   exposure score, owner, early-warning trigger, mitigation plan, and
   contingency plan.
3. Define time-boxed **De-Risk Spikes (`SPIKE-###`)** for high-impact technical
   unknowns (e.g., performance/latency budgets, unfamiliar hardware or APIs,
   numerical precision, third-party dependencies, concurrency behavior).
4. Execute required spikes strictly inside `spikes/<SPIKE-ID>/`, record
   empirical findings back in `03-derisk-and-hazard-plan.md`, and feed outcomes
   into architecture choices.
5. *(Optional, `High-Assurance` / `Aerospace Overlay`)*: Populate the
   Preliminary Hazard Analysis section (`HAZ-###`) linking each hazard to
   mitigating `SSR-###` / `HLR-###` requirements.

### Phase 4: Software Architecture Design & Interface Control (`ARCH-###`, `ICD-###`, `ADR-###`)

1. Author `docs/v-model/04-architecture-and-icd.md` using
   [`resources/templates/04-architecture-and-icd.md`](./resources/templates/04-architecture-and-icd.md).
2. Define software components (`ARCH-###`), responsibility and isolation
   boundaries, concurrency/execution model, resource budgets, and fault/error
   handling strategy *(adding formal time/space partitioning and FDIR where
   required by the system or chosen overlay)*.
3. Specify internal and external interfaces (`ICD-###`): schemas/payloads,
   types, units, serialization/byte order, timing/rates, integrity checks, and
   timeout/error contracts.
4. Capture major trade-offs as Architecture Decision Records (`ADR-###`) noting
   rejected alternatives and rationale.
5. Trace every `HLR-###` (and any `SSR-###`) to one or more `ARCH-###`/`ICD-###`
   elements; flag any derived architectural requirement as `DER-###` *(with a
   Safety Impact Assessment if using `High-Assurance` / `Aerospace Overlay`)*.
6. **Gate — PDR (Preliminary Design Review)**: Confirm the architecture covers
   all requirements, retires key risks, and pins down crisp ICDs.

### Phase 5: Technical Guide Creation (`GUIDE-###`)

1. Author `docs/v-model/05-technical-guide.md` using
   [`resources/templates/05-technical-guide.md`](./resources/templates/05-technical-guide.md).
2. Document everything an engineer or agent needs to build, test, and release
   reproducibly:
   - Pinned toolchain/dependency versions and build configuration *(add optional
     tool qualification notes only under the `Aerospace Overlay`)*.
   - Project coding conventions, linting, formatting, and static-analysis rules
     *(apply safety subsets like MISRA or Power of 10 only when chosen for the
     project)*.
   - Error-handling, concurrency, memory, and numeric/unit conventions suited to
     the target language and domain.
   - Traceability annotation syntax (`@trace <ID>`) for code and tests.
   - Exact build, test, coverage, and traceability-audit commands (plus CI/CD
     and any simulation or hardware-test environment steps if applicable).

### Phase 6: Timeline Planning & Issue Ticket Creation/Tracking (`MS-###`, `TKT-###`)

1. Author `docs/v-model/06-timeline-and-milestones.md` using
   [`resources/templates/06-timeline-and-milestones.md`](./resources/templates/06-timeline-and-milestones.md).
   - Define milestones (`MS-###`) mapped to the project's V-Model gates.
   - Build a Work Breakdown Structure (WBS), dependency order, critical path,
     de-risk buffers, and dedicated verification/validation time.
2. Break work into traceable issue tickets (`TKT-###`) using
   [`resources/templates/07-issue-ticket.md`](./resources/templates/07-issue-ticket.md)
   and index them in `tickets/BACKLOG.md` (and/or sync with an external tracker).
   - Every ticket specifies `Traces-To` (`HLR`/`ARCH`/`LLR`/`RSK`/`MS`),
     `Milestone` (`MS-###`), `Depends-On`, `Definition of Ready`, `Definition of
     Done`, and `Verification Evidence`.
   - Track statuses cleanly (`BACKLOG` -> `READY` -> `IN_PROGRESS` ->
     `IN_REVIEW` -> `VERIFIED` -> `CLOSED`), closing only once verification
     evidence is recorded.

### Phase 7: Detailed Design & Low-Level Requirements (`LLR-###`, `DES-###`, `DER-###`)

1. Author `docs/v-model/07-detailed-design-spec.md` using
   [`resources/templates/08-detailed-design-spec.md`](./resources/templates/08-detailed-design-spec.md).
2. Decompose each `HLR-###` (and any `SSR-###`) + `ARCH-###` into testable
   Low-Level Requirements (`LLR-###`) and module-level Detailed Design specs
   (`DES-###`): state transitions, algorithms, formulas with units/bounds, data
   structures, boundary behaviors, and error paths.
3. Flag any derived LLR as `DER-###` with rationale *(plus `Safety-Impact` when
   using `High-Assurance` / `Aerospace Overlay`)*.
4. Update `docs/v-model/rtm.csv` and connect `TKT-###` tickets to `LLR-###`.
5. **Gate — CDR (Critical Design Review)**: Confirm every `LLR` is unambiguous,
   consistent with `ARCH`/`ICD`, and directly unit-testable.

### Phase 8: Traceable Implementation (`SRC`)

1. **Pre-Branch RFC Gate**: Before creating a branch and committing changes,
   verify the active `TKT-###` is `READY`, upstream `LLR-###`/`DES-###` are
   baselined, and an `RFC-###` (`docs/v-model/rfcs/RFC-###-<slug>.md`) has been
   **created, socialized, and aligned** with reviewers/stakeholders.
2. Create the feature/fix branch and implement code cleanly following
   `05-technical-guide.md`, `DES-###`, and the approved `RFC-###`.
3. Add machine-parseable traceability annotations to every production module
   and key symbol (see
   [`references/traceability-schema.md`](./references/traceability-schema.md)):
   ```text
   @trace LLR-001, LLR-002, ARCH-001, DES-001
   ```
4. Avoid untraced, gold-plated, or dead code. Mark genuinely non-behavioral
   boilerplate `@trace-exempt <reason>`; tag and justify defensive code.
5. Run build checks, linters, type checks, and static analysis.
6. Reference `RFC-###`, `TKT-###`, and `LLR-###` in commits and pull requests.
7. Complete code review per the chosen assurance profile before merging.

### Phase 9: Unit Verification & Coverage (`UT-###` <-> `LLR-###`)

1. Author `docs/v-model/08-verification-plan.md` using
   [`resources/templates/09-verification-plan-and-test-spec.md`](./resources/templates/09-verification-plan-and-test-spec.md)
   (recommended: draft `UT`/`IT`/`ST`/`AT` outlines in parallel with their
   paired left-leg phases).
2. Write requirements-based unit tests (`UT-###`) in `tests/unit/` covering:
   - Normal-range behavior and equivalence classes
   - Boundary and edge conditions
   - Invalid inputs, error handling, and robustness / fault paths
   - State transitions specified in `DES-###`
3. Annotate every test with `@trace UT-###, LLR-###`.
4. Measure test coverage against the target declared in `00-project-plan.md`
   *(only applying DO-178C Statement/Decision/MC/DC thresholds if using the
   `Aerospace Overlay` — see
   [`references/verification-and-validation.md`](./references/verification-and-validation.md))*.
5. Resolve coverage gaps by adding missing tests, adding missing `DER`/`LLR`
   specs, deleting dead code, or documenting justified defensive branches.

### Phase 10: Integration Verification (`IT-###` <-> `ARCH-###`, `ICD-###`)

1. Implement and run integration tests (`IT-###`) in `tests/integration/`
   covering every `ARCH-###` interaction and `ICD-###` contract: interface
   schemas, serialization, error/timeout propagation, cross-module data and
   control flow, concurrency, and performance/resource bounds.
2. Annotate integration tests with `@trace IT-###, ARCH-###, ICD-###`.
3. **Gate — TRR (Test Readiness Review)**: Confirm `IT-###` results pass, test
   procedures for `ST-###`/`AT-###` are ready, and the test environment matches
   the release candidate.

### Phase 11: System Verification (`ST-###` <-> `HLR-###`)

1. Execute all system verification cases (`ST-###`) in `tests/system/` (plus
   any recorded `Analysis`, `Inspection`, or `Demonstration` evidence) against
   every `HLR-###` (and any `SSR-###` / `HAZ-###` mitigations if present).
2. Annotate system tests with `@trace ST-###, HLR-###`.
3. Log any unexpected failure as a defect ticket (`TKT-###`) so fixes stay
   traceable and trigger targeted regression reruns.

### Phase 12: Acceptance Validation, Traceability Audit & Release Summary (`AT-###`, `VR-###`)

1. Execute Acceptance Validation (`AT-###`) in `tests/acceptance/` against
   `SYS-REQ-###` and `ConOps` operational scenarios in a representative
   environment.
2. Record verification and validation results (`VR-###`), coverage numbers,
   static-analysis results, build commit hash, and any open defect dispositions
   in `docs/v-model/09-verification-report.md` using
   [`resources/templates/10-verification-report.md`](./resources/templates/10-verification-report.md).
3. Update `docs/v-model/rtm.csv` so every requirement links end-to-end through
   its `VR-###` record and status (`VERIFIED_PASS` / `VERIFIED_FAIL` /
   `WAIVED`).
4. Run the automated bidirectional traceability auditor:
   ```bash
   # Standard profile:
   python3 <skill-dir>/scripts/verify_traceability.py \
     --root . \
     --strict \
     --require-verified \
     --format markdown

   # Add --safety-critical when using High-Assurance or Aerospace Overlay:
   python3 <skill-dir>/scripts/verify_traceability.py \
     --root . \
     --strict \
     --require-verified \
     --safety-critical \
     --format markdown
   ```
5. Resolve all reported findings (missing trace links, dangling IDs, untraced
   code/tests, dependency cycles, spike leaks, or unverified requirements).
6. **Gate — FCA / PCA / Release**: Confirm all requirements are verified and
   validated (FCA), artifacts and `rtm.csv` match the tagged commit/build hash
   (PCA), and all required `TKT-###` tickets are `VERIFIED` and `CLOSED`.

---

## Adapting to Existing Codebases (Brownfield)

When adopting this skill on an existing repository:

1. Record a starting baseline commit and select an Assurance Profile.
2. Backfill `SYS-REQ`, `HLR`, `ARCH`/`ICD`, and `LLR` from existing docs and
   code, tagging inferred requirements `[INFERRED — NEEDS REVIEW]`.
3. Capture known risks and legacy gaps as `RSK-###` entries in
   `03-derisk-and-hazard-plan.md`.
4. Add `@trace` tags to existing `src/` and `tests/`, run
   `verify_traceability.py` to surface gaps, and open `TKT-###` tickets to close
   them incrementally.

---

## Validation Checklist Before Declaring Completion

- [ ] Assurance Profile (`Standard`, `High-Assurance`, or `Aerospace Overlay`) and gate tailoring recorded in `00-project-plan.md`
- [ ] All applicable V-Model docs created: requirements, de-risk plan, architecture & ICD, technical guide, timeline, detailed design, verification plan, and verification report
- [ ] Each change had an `RFC-###` created, socialized, and aligned before branching and committing
- [ ] Issue tickets (`tickets/` or synced tracker) trace to requirements/design/risks and match actual status
- [ ] Derived requirements (`DER-###`) are explicitly labeled with rationale *(plus `Safety-Impact` if `--safety-critical` profile is active)*
- [ ] Production code (`src/`) has zero untraced files, zero dead code, and zero imports/references to `spikes/`
- [ ] Static checks, tests, and coverage meet the targets set in `00-project-plan.md` *(plus any opted-in aerospace overlay criteria)*
- [ ] `verify_traceability.py --root . --strict --require-verified` exits `0` *(with `--safety-critical` if applicable)*
- [ ] `09-verification-report.md` and `rtm.csv` accurately match executed verification runs
