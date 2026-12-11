---
name: v-model-software-development
description: >-
  Aerospace-compatible, safety-critical V-Model software development lifecycle
  skill covering requirements planning, de-risk and hazard planning,
  architecture and ICD design, technical guide creation, timeline and milestone
  planning, issue ticket creation and tracking, detailed design, traceable
  implementation, and full Verification & Validation (V&V). Use when building,
  planning, or auditing software that requires formal V-Model rigor, aerospace
  safety-critical compatibility (DO-178C, ARP4754A, NASA NPR 7150.2,
  ECSS-E-ST-40C), and 100% end-to-end bidirectional traceability across all
  requirements, design artifacts, tickets, source code, tests, and verification
  evidence.
---

# V-Model Software Development (Aerospace & Safety-Critical Compatible)

Execute disciplined, end-to-end **V-Model software engineering** where every
artifact, issue ticket, line of production code, test case, and verification
record is **100% bidirectionally traceable** back to baselined requirements and
validated against operational intent.

This workflow is compatible with aerospace safety-critical software assurance
standards (**RTCA DO-178C / EUROCAE ED-12C**, **SAE ARP4754A/B**, **NASA NPR
7150.2**, and **ECSS-E-ST-40C**) and scales via **Design Assurance Level (DAL A
through DAL E)** tailoring.

---

## Core Non-Negotiable Invariants

Enforce these rules across every phase unless the user explicitly tailors them
down in the Project Plan for a lower DAL:

1. **No Code Without Baselined Requirements & Design**: Do not write production
   code (`src/`) until the corresponding `SYS-REQ` -> `HLR`/`SSR` -> `ARCH` ->
   `LLR`/`DES` chain and an active `TKT` exist and pass their gate review.
2. **100% Bidirectional Traceability**: Every artifact must trace **backward**
   to its parent rationale (preventing gold-plating and dead/unintended
   functionality) and **forward** to its decomposition, implementation, and
   verification evidence (preventing missing requirements or untested behavior).
   Run [`scripts/verify_traceability.py`](./scripts/verify_traceability.py) at
   every milestone gate.
3. **Derived Requirements Require Safety Impact Assessment**: Any requirement
   introduced during architecture or detailed design (`DER-###`) that does not
   directly trace to a parent `HLR`/`SYS-REQ` must be explicitly flagged and
   evaluated for hazard/safety impact (`HAZ-###` or documented `SIA-NONE`).
4. **Quarantine De-Risk Spikes**: Exploratory prototypes (`SPIKE-###`) live in
   `spikes/` only. Never promote spike code directly into `src/`; convert
   learnings into `ADR`/`ARCH`/`LLR` and re-implement cleanly under V-Model
   controls.
5. **Verification vs. Validation Separation**:
   - **Verification** (*"Did we build the system right?"*): Prove each right-leg
     level meets its paired left-leg specification (`UT` -> `LLR`, `IT` ->
     `ARCH`/`ICD`, `ST` -> `HLR`/`SSR`).
   - **Validation** (*"Did we build the right system?"*): Prove the integrated
     product fulfills stakeholder intent and operational scenarios (`AT` ->
     `SYS-REQ` / `ConOps`).
6. **Independence Proportional to Criticality**: For **DAL A / B** (or NASA
   Class A / B), verification artifacts, test cases, and formal reviews must be
   authored or reviewed independently from the code author (when using AI
   agents, use an independent reviewer/verifier pass or subagent operating from
   specifications rather than implementation details).

---

## V-Model Lifecycle Map & Gate Architecture

```text
LEFT LEG (Definition & Decomposition)                RIGHT LEG (Verification & Validation)

[Phase 1] ConOps & System Reqs (SYS-REQ) <====AT====> [Phase 12] Acceptance Validation (AT, VR, SAS)
    |  Gate: SRR                                          ^  Gate: FCA / PCA / RRR
    v                                                     |
[Phase 2] SW Reqs & Safety Reqs (HLR, SSR) <==ST====> [Phase 11] System Verification (ST, VR)
    |  Gate: SwRR                                         ^  Gate: TRR (before formal ST/AT)
    v                                                     |
[Phase 3] De-Risk & Hazard Plan (HAZ, RSK, SPIKE)         |
    |                                                     |
    v                                                     |
[Phase 4] Architecture & ICD (ARCH, ICD, ADR) <=IT==> [Phase 10] Integration Verification (IT, VR)
    |  Gate: PDR                                          ^
    v                                                     |
[Phase 5] Technical Guide (GUIDE)                         |
    |                                                     |
    v                                                     |
[Phase 6] Timeline & Issue Tracking (MS, TKT)             |
    |                                                     |
    v                                                     |
[Phase 7] Detailed Design & LLRs (LLR, DES, DER)<=UT> [Phase 9]  Unit Verification & Coverage (UT, VR)
    |  Gate: CDR                                          ^
    +-----------------------> [Phase 8] Implementation (SRC) ---+
                                     (APEX)
```

---

## Workspace Layout Convention

Create and maintain this canonical layout inside the target project repository:

```text
<project-root>/
├── docs/
│   └── v-model/
│       ├── 00-project-plan.md                 # Scope, DAL/Class tailoring, CM & review policy
│       ├── 01-conops-and-system-reqs.md       # SYS-REQ-###
│       ├── 02-software-requirements-spec.md   # HLR-###, SSR-###
│       ├── 03-derisk-and-hazard-plan.md       # HAZ-###, RSK-###, SPIKE-###
│       ├── 04-architecture-and-icd.md         # ARCH-###, ICD-###, ADR-###
│       ├── 05-technical-guide.md              # GUIDE-### (toolchain, coding std, CI, HIL/SIL)
│       ├── 06-timeline-and-milestones.md      # MS-###, WBS, critical path, burn-up
│       ├── 07-detailed-design-spec.md         # LLR-###, DES-###, DER-###
│       ├── 08-verification-plan.md            # V&V strategy, test specs (UT/IT/ST/AT-###)
│       ├── 09-verification-report.md          # VR-###, coverage metrics, anomaly log, SAS
│       └── rtm.csv                            # Master Bidirectional Traceability Matrix
├── tickets/
│   ├── BACKLOG.md                             # Index of all TKT-### items and statuses
│   └── TKT-001-<slug>.md                      # Traceable issue tickets (or synced with tracker)
├── spikes/                                    # Quarantined de-risk prototypes (never deployed)
├── src/                                       # Production code with @trace annotations
└── tests/
    ├── unit/                                  # UT-### tests tracing to LLR-###
    ├── integration/                           # IT-### tests tracing to ARCH-### / ICD-###
    ├── system/                                # ST-### tests tracing to HLR-### / SSR-###
    └── acceptance/                            # AT-### tests tracing to SYS-REQ-###
```

---

## Step-by-Step Execution Procedure

Read the detailed reference documents on demand as you enter each phase:

- **Aerospace Standards & DAL Tailoring**:
  [`references/aerospace-compliance.md`](./references/aerospace-compliance.md)
- **Detailed Phase Entry/Exit Criteria & Gate Reviews**:
  [`references/v-model-lifecycle.md`](./references/v-model-lifecycle.md)
- **Traceability IDs, Annotations & RTM Schema**:
  [`references/traceability-schema.md`](./references/traceability-schema.md)
- **V&V Methods, Structural Coverage & Independence**:
  [`references/verification-and-validation.md`](./references/verification-and-validation.md)

### Phase 0: Project Initialization & Criticality Classification

1. Confirm with the user (or infer and explicitly state for approval):
   - System purpose, target platform/runtime, and safety criticality (**DAL A /
     B / C / D / E**, or NASA Class A–D).
   - Applicable standards (DO-178C, ARP4754A, NASA NPR 7150.2, ECSS-E-ST-40C,
     MISRA/JSF/Power-of-10).
   - Issue tracker mode: repo-native `tickets/` markdown files, GitHub Issues,
     Jira/Linear, or synced hybrid.
2. Scaffold the workspace directory structure (`docs/v-model/`, `tickets/`,
   `spikes/`, `src/`, `tests/{unit,integration,system,acceptance}`).
3. Initialize `docs/v-model/00-project-plan.md` from
   [`resources/templates/00-project-plan.md`](./resources/templates/00-project-plan.md)
   documenting DAL tailoring, baseline naming, branching/PR rules, and required
   milestone gates.
4. Initialize `docs/v-model/rtm.csv` from
   [`resources/templates/11-rtm.csv`](./resources/templates/11-rtm.csv).

### Phase 1: Concept of Operations & System Requirements (`SYS-REQ-###`)

1. Author `docs/v-model/01-conops-and-system-reqs.md` using
   [`resources/templates/01-conops-and-system-requirements.md`](./resources/templates/01-conops-and-system-requirements.md).
2. Capture mission profile, operational modes (Init, Nominal, Degraded,
   Safe/Abort, Maintenance), external interfaces, timing/resource budgets, and
   regulatory/safety objectives.
3. Write numbered `SYS-REQ-###` statements using strict **"shall"** language,
   quantitative acceptance criteria, and assigned Verification Method (`Test`,
   `Analysis`, `Inspection`, or `Demonstration`).
4. **Gate — SRR (System Requirements Review)**: Verify completeness,
   non-ambiguity, testability, and stakeholder alignment before proceeding.

### Phase 2: Software Requirements Planning & Specification (`HLR-###`, `SSR-###`)

1. Author `docs/v-model/02-software-requirements-spec.md` using
   [`resources/templates/02-software-requirements-spec.md`](./resources/templates/02-software-requirements-spec.md).
2. Decompose every `SYS-REQ-###` allocated to software into atomic High-Level
   Requirements (`HLR-###`) and Software Safety Requirements (`SSR-###`).
3. Every `HLR`/`SSR` must include:
   - `Traces-To`: parent `SYS-REQ-###` (and/or `HAZ-###`)
   - `DAL`: assigned assurance level
   - `Verification-Method`: `Test` | `Analysis` | `Inspection` | `Demonstration`
   - `Acceptance-Criteria`: exact measurable pass/fail thresholds (units,
     tolerances, latency bounds)
4. Update `docs/v-model/rtm.csv` with all `SYS-REQ` -> `HLR`/`SSR` mappings.
5. **Gate — SwRR (Software Requirements Review)**: Confirm zero orphan HLRs,
   zero unallocated `SYS-REQ`s, and full INCOSE/DO-178C requirement quality.

### Phase 3: De-Risk Planning, Hazard Analysis & Spikes (`HAZ-###`, `RSK-###`, `SPIKE-###`)

1. Author `docs/v-model/03-derisk-and-hazard-plan.md` using
   [`resources/templates/03-derisk-and-hazard-plan.md`](./resources/templates/03-derisk-and-hazard-plan.md).
2. Perform preliminary hazard analysis (`HAZ-###`: failure condition, severity
   classification Catastrophic/Hazardous/Major/Minor/No-Safety-Effect,
   mitigation requirement link to `SSR-###`).
3. Build the Technical & Program Risk Register (`RSK-###`): likelihood, impact,
   exposure score, owner, early warning trigger, mitigation plan, and
   contingency plan.
4. Define time-boxed **De-Risk Spikes (`SPIKE-###`)** for every High/Critical
   technical uncertainty (e.g., WCET timing, hardware interface quirks, numeric
   precision, third-party COTS/library determinism).
5. Execute required spikes inside `spikes/<SPIKE-ID>/`, record empirical
   findings back in `03-derisk-and-hazard-plan.md`, and feed architectural
   constraints into Phase 4.

### Phase 4: Software Architecture Design & Interface Control (`ARCH-###`, `ICD-###`, `ADR-###`)

1. Author `docs/v-model/04-architecture-and-icd.md` using
   [`resources/templates/04-architecture-and-icd.md`](./resources/templates/04-architecture-and-icd.md).
2. Define architectural components (`ARCH-###`), partitioning/isolation
   boundaries (time & space partitioning, privilege separation, memory budgets),
   concurrency/scheduling model, and Fault Detection, Isolation, and Recovery
   (FDIR).
3. Define every internal and external boundary in an Interface Control Document
   section (`ICD-###`): message schemas, units, endianness, rates, error codes,
   CRC/integrity checks, and timeout behaviors.
4. Record key trade-offs as Architecture Decision Records (`ADR-###`) with
   considered alternatives and safety/performance rationale.
5. Trace every `HLR-###` and `SSR-###` to one or more `ARCH-###`/`ICD-###`
   elements; flag any derived architectural requirements as `DER-###` with a
   safety impact assessment.
6. **Gate — PDR (Preliminary Design Review)**: Confirm architecture satisfies
   all HLRs/SSRs, retires critical risks, and defines crisp ICDs.

### Phase 5: Technical Guide Creation (`GUIDE-###`)

1. Author `docs/v-model/05-technical-guide.md` using
   [`resources/templates/05-technical-guide.md`](./resources/templates/05-technical-guide.md).
2. Document everything an engineer or agent needs to build, verify, and release
   deterministically:
   - Pinned toolchain versions, deterministic build flags, and tool
     qualification notes (DO-330 TQL if applicable).
   - Coding standard and safety subset (e.g., MISRA C/C++, JSF AV, NASA Power
     of 10, strict Rust `#![forbid(unsafe_code)]`, or typed Python/Go profiles).
   - Memory, concurrency, error-handling, and numeric/floating-point rules.
   - Traceability annotation syntax (`@trace <ID>`) for code and tests.
   - Local, SIL, PIL, and HIL execution instructions, static analyzers,
     sanitizers, coverage tools, and CI gate commands.

### Phase 6: Timeline Planning & Issue Ticket Creation/Tracking (`MS-###`, `TKT-###`)

1. Author `docs/v-model/06-timeline-and-milestones.md` using
   [`resources/templates/06-timeline-and-milestones.md`](./resources/templates/06-timeline-and-milestones.md).
   - Define milestones (`MS-###`) aligned to V-Model gates (`SRR`, `SwRR`,
     `PDR`, `CDR`, `TRR`, `FCA/PCA`, `Release`).
   - Build the Work Breakdown Structure (WBS), dependency graph, critical path,
     de-risk schedule buffers, and verification time allocation (typically
     40–60% of schedule for safety-critical systems).
2. Decompose work into traceable issue tickets (`TKT-###`) using
   [`resources/templates/07-issue-ticket.md`](./resources/templates/07-issue-ticket.md)
   and register them in `tickets/BACKLOG.md` (and/or the team's external issue
   tracker).
   - Every ticket MUST specify `Traces-To` (`HLR`/`SSR`/`ARCH`/`LLR`/`RSK`),
     `Milestone` (`MS-###`), `Depends-On`, `Definition of Ready`, `Definition of
     Done`, and required `Verification Evidence`.
   - Keep ticket status synchronized (`BACKLOG` -> `READY` -> `IN_PROGRESS` ->
     `IN_REVIEW` -> `VERIFIED` -> `CLOSED`). Never close a ticket without
     recorded verification evidence.

### Phase 7: Detailed Design & Low-Level Requirements (`LLR-###`, `DES-###`, `DER-###`)

1. Author `docs/v-model/07-detailed-design-spec.md` using
   [`resources/templates/08-detailed-design-spec.md`](./resources/templates/08-detailed-design-spec.md).
2. Decompose each `HLR-###`/`SSR-###` + `ARCH-###` into verifiable Low-Level
   Requirements (`LLR-###`) and Detailed Design specs (`DES-###`): exact state
   transition tables, algorithms, mathematical equations with units/bounds,
   data structures, error/fault branches, and WCET/stack budgets.
3. Flag any derived LLR as `DER-###` and record its Safety Impact Assessment.
4. Update `docs/v-model/rtm.csv` and link `TKT-###` tickets to `LLR-###`.
5. **Gate — CDR (Critical Design Review)**: Verify every `LLR` is unambiguous,
   complete, consistent with `ARCH`/`ICD`, and directly testable.

### Phase 8: Safety-Critical Implementation (`SRC`)

1. Verify the active `TKT-###` meets its Definition of Ready and all upstream
   `LLR-###`/`DES-###` are baselined.
2. Implement code strictly following `05-technical-guide.md` and `DES-###`.
3. Add machine-parseable traceability headers/tags to every module and public
   unit (see [`references/traceability-schema.md`](./references/traceability-schema.md)):
   ```text
   @trace LLR-001, LLR-002, ARCH-001, DES-001
   ```
4. Prohibit dead, unreachable, or untraceable code. If defensive/deactivated
   code is required for safety, tag it (`@trace SSR-###` or `@defensive`) and
   document its justification and analysis.
5. Run all static analyzers, linters, type checks, and compiler warnings as
   errors.
6. Reference `TKT-###` and `LLR-###` in every commit message and PR description.
7. Perform peer review (independent reviewer for DAL A–B) against a formal code
   review checklist before merging.

### Phase 9: Unit Verification & Structural Coverage (`UT-###` <-> `LLR-###`)

1. Author `docs/v-model/08-verification-plan.md` using
   [`resources/templates/09-verification-plan-and-test-spec.md`](./resources/templates/09-verification-plan-and-test-spec.md)
   (ideal practice: draft `UT`/`IT`/`ST`/`AT` test specifications in parallel
   with their matching left-leg phase!).
2. Implement requirements-based unit tests (`UT-###`) in `tests/unit/` covering:
   - Normal-range inputs
   - Boundary and equivalence-class edge values
   - Robustness / off-nominal / fault-injection / invalid inputs
   - State transition completeness
3. Annotate every test with `@trace UT-###, LLR-###`.
4. Measure structural coverage against the project's DAL target (see
   [`references/verification-and-validation.md`](./references/verification-and-validation.md)):
   - **DAL A**: 100% Statement + 100% Decision + 100% MC/DC + Data/Control Coupling
   - **DAL B**: 100% Statement + 100% Decision + Data/Control Coupling
   - **DAL C**: 100% Statement + Data/Control Coupling
   - **DAL D/E**: Project-defined coverage baseline + 100% requirements coverage
5. Investigate any coverage gap: either add missing requirements-based tests,
   add missing derived `LLR`s, remove dead code, or document justified
   deactivated code.

### Phase 10: Integration Verification (`IT-###` <-> `ARCH-###`, `ICD-###`)

1. Implement and execute integration tests (`IT-###`) in `tests/integration/`
   verifying every `ARCH-###` interaction and `ICD-###` contract:
   - Interface protocol conformance, serialization/endianness, CRC, timeouts
   - Data coupling and control coupling across modules
   - Concurrency, scheduling determinism, resource/memory ceilings, and WCET
   - Partitioning/isolation and FDIR fault-propagation boundaries
2. Annotate every integration test with `@trace IT-###, ARCH-###, ICD-###`.
3. **Gate — TRR (Test Readiness Review)**: Confirm test procedures, test
   environment/harness configuration, baseline software build, and open defect
   disposition before formal system/acceptance testing.

### Phase 11: System Verification (`ST-###` <-> `HLR-###`, `SSR-###`)

1. Execute all formal system verification cases (`ST-###`) in `tests/system/`
   (plus recorded `Analysis`, `Inspection`, and `Demonstration` artifacts) for
   every `HLR-###` and `SSR-###`.
2. Explicitly verify every `HAZ-###` mitigation and `RSK-###` control under
   fault-injection / abnormal scenarios.
3. Annotate every system test with `@trace ST-###, HLR-###` (and `SSR-###` /
   `HAZ-###`).

### Phase 12: Acceptance Validation, Traceability Audit & Certification Package (`AT-###`, `VR-###`)

1. Execute Acceptance Validation (`AT-###`) in `tests/acceptance/` against
   `SYS-REQ-###` and `ConOps` operational scenarios (on target or qualified
   representative environment).
2. Record all verification and validation results (`VR-###`), structural
   coverage reports, static analysis logs, and Problem Reports / Anomalies in
   `docs/v-model/09-verification-report.md` using
   [`resources/templates/10-verification-report.md`](./resources/templates/10-verification-report.md).
3. Update `docs/v-model/rtm.csv` so every row links end-to-end through `VR-###`
   with final status (`PASS` / `FAIL` / `WAIVED`).
4. Run the automated traceability auditor:
   ```bash
   python3 <skill-dir>/scripts/verify_traceability.py \
     --root . \
     --strict \
     --require-verified \
     --format markdown
   ```
5. Resolve every audit error (missing trace link, orphan code/test, unverified
   requirement, dangling ID, missing derived-requirement safety assessment).
6. **Gate — FCA / PCA / RRR (Functional & Physical Configuration Audits, Release
   Readiness Review)**: Confirm configuration baselines match verified build
   hashes, all safety-critical defects are closed, all `TKT-###` are `VERIFIED`
   and `CLOSED`, and the Software Accomplishment Summary (SAS) is signed off.

---

## Adapting to Existing Codebases (Brownfield / Reverse-Engineering)

When applying this skill to an existing codebase that lacks V-Model artifacts:

1. Freeze a baseline commit and classify the system's DAL.
2. Reverse-engineer `SYS-REQ`, `HLR`/`SSR`, `ARCH`/`ICD`, and `LLR` from
   existing specs, stakeholder interviews, and code—explicitly marking inferred
   items `[INFERRED — NEEDS STAKEHOLDER SIGN-OFF]`.
3. Create `03-derisk-and-hazard-plan.md` capturing technical debt and
   unverified legacy paths as `RSK-###` / `HAZ-###`.
4. Add `@trace` annotations to existing code and tests, identify gaps with
   `verify_traceability.py`, and create `TKT-###` tickets to close every gap
   before shipping new features.

---

## Validation Checklist Before Declaring Completion

Before reporting any phase or full project complete, verify:

- [ ] Project DAL/Class and tailoring documented in `00-project-plan.md`
- [ ] All applicable Left-Leg, Apex, and Right-Leg artifacts created and baselined
- [ ] Technical Guide (`05-technical-guide.md`), De-Risk Plan (`03-derisk-and-hazard-plan.md`), Timeline (`06-timeline-and-milestones.md`), and Issue Tickets (`tickets/`) are current and consistent
- [ ] All `DER-###` derived requirements have documented Safety Impact Assessments
- [ ] Production code (`src/`) contains zero untraced modules, zero dead code, and zero quarantined spike code
- [ ] Structural coverage and static analysis meet the declared DAL target
- [ ] `verify_traceability.py --root . --strict --require-verified` exits `0`
- [ ] Verification Report (`09-verification-report.md`) and `rtm.csv` match actual executed test outputs
