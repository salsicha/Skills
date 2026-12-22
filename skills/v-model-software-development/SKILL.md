---
name: v-model-software-development
description: >-
  End-to-end V-Model software development best-practice framework covering
  requirements planning, de-risk and failure-mode planning with quarantined
  spikes, architecture and ICD design, third-party dependency isolation,
  technical guide creation, timeline and milestone planning, traceable issue
  tickets, pre-branch RFC socialization, detailed design, traceable
  implementation, configuration data verification, built-artifact verification,
  independent review checklists, reproducible release manifests, process
  assurance, and 100% bidirectional traceability. Use when planning, building,
  verifying, or auditing software with disciplined V-Model engineering rigor.
---

# V-Model Software Development

Execute disciplined, end-to-end **V-Model software engineering** where every
requirement, risk, architecture decision, RFC, issue ticket, source module,
configuration/data artifact, test case, and verification record is **100%
bidirectionally traceable** and thoroughly verified and validated.

---

## Rigor Tiers (Select in Phase 0)

Scale review independence and coverage depth to the cost of failure:

| Tier | When to Use | Practices Activated |
| :--- | :--- | :--- |
| **`Standard` (default)** | Production services, libraries, tools, and apps needing high reliability | Full V-Model lifecycle, risk register & quarantined spikes, ICDs & dependency wrappers, pre-branch socialized RFCs, concrete review checklists (reqs/design/code/tests), config & built-artifact verification, peer review, reproducible release manifests, process assurance, and 100% bidirectional traceability. |
| **`High-Criticality`** | Mission-critical, security-sensitive, financial, or hardware-controlling systems | Adds failure-mode/hazard tracking (`HAZ-###`) & critical safety/fault requirements (`SSR-###`), mandatory impact analysis on derived requirements (`DER-###`), independent reviewer/verifier (distinct person or clean-context agent pass), stricter branch/condition coverage, and bounded resource/deterministic coding rules. |

---

## Core V-Model Invariants

1. **No Code Without Baselined Requirements & Design**: Write production code
   (`src/`) only against defined upstream specs (`SYS-REQ` -> `HLR` -> `ARCH`
   -> `LLR`/`DES`) and an active ticket (`TKT-###`).
2. **Create and Socialize an RFC Before Branching or Committing**: Before
   creating a git branch and committing changes, author an `RFC-###`
   (`docs/v-model/rfcs/RFC-###-<slug>.md` from
   [`resources/templates/12-rfc.md`](./resources/templates/12-rfc.md)) covering
   scope, traced IDs, approach, alternatives, risks/rollback, and verification
   plan, and **socialize it** with reviewers/stakeholders until aligned.
3. **100% Bidirectional Traceability**: Every artifact traces **backward** to
   its rationale (preventing gold-plating and dead code) and **forward** to
   implementation and verification evidence (preventing untested behavior). Run
   [`scripts/verify_traceability.py`](./scripts/verify_traceability.py) at
   every gate.
4. **Flag Derived Requirements Explicitly**: Label requirements introduced
   during design (`DER-###`) with explicit rationale and failure/impact review
   so hidden assumptions never slip in unverified.
5. **Quarantine De-Risk Spikes**: Exploratory prototypes (`SPIKE-###`) stay in
   `spikes/` only. Never ship or import spike code in `src/`; distill findings
   into `ADR`/`ARCH`/`LLR` and re-implement cleanly.
6. **Separate Verification From Validation**:
   - **Verification** (*"Did we build it right?"*): Prove each right-leg level
     matches its left-leg spec (`UT` -> `LLR`, `IT` -> `ARCH`/`ICD`, `ST` ->
     `HLR`), including **verifying the built artifact** and **configuration
     data**, not only mocked unit tests.
   - **Validation** (*"Did we build the right thing?"*): Prove the integrated
     system fulfills user/operational scenarios (`AT` -> `SYS-REQ` / `ConOps`).
7. **Review Artifacts, Tests, and Process**: Apply structured checklists to
   requirements, design, code, **the tests and test results themselves**, and
   final process conformance before release.

---

## V-Model Lifecycle Map

```text
LEFT LEG (Definition & Decomposition)                   RIGHT LEG (Verification & Validation)

[Phase 1] ConOps & System Reqs (SYS-REQ) <====AT=====> [Phase 12] Acceptance Validation & Release (AT, VR)
    |  Gate: SRR                                           ^  Gate: FCA / PCA / Process Assurance
    v                                                      |
[Phase 2] Software Requirements (HLR, SSR*) <=ST=====> [Phase 11] System Verification (ST, VR)
    |  Gate: SwRR                                          ^  Gate: TRR (before formal ST/AT)
    v                                                      |
[Phase 3] De-Risk & Failure Plan (RSK, SPIKE, HAZ*)        |
    |                                                      |
    v                                                      |
[Phase 4] Architecture & ICD (ARCH, ICD, ADR) <=IT===> [Phase 10] Integration & Built-Artifact V&V (IT, VR)
    |  Gate: PDR                                           ^
    v                                                      |
[Phase 5] Technical Guide (GUIDE)                          |
    |                                                      |
    v                                                      |
[Phase 6] Timeline & Issue Tracking (MS, TKT)              |
    |                                                      |
    v                                                      |
[Phase 7] Detailed Design & LLRs (LLR, DES, DER)<=UT=> [Phase 9]  Unit, Config & Coverage V&V (UT, VR)
    |  Gate: CDR  -->  [Pre-Branch RFC-###]                ^
    +-----------------------> [Phase 8] Implementation (SRC, CFG) ---+
                                     (APEX)

* Optional high-criticality extensions: SSR-### (Phase 2) and HAZ-### (Phase 3).
```

---

## Workspace Layout

```text
<project-root>/
├── docs/v-model/
│   ├── 00-project-plan.md                 # Scope, rigor tier, CM, RFC & review policy
│   ├── 01-conops-and-system-reqs.md       # SYS-REQ-###
│   ├── 02-software-requirements-spec.md   # HLR-### (and optional SSR-###)
│   ├── 03-derisk-and-hazard-plan.md       # RSK-###, SPIKE-### (and optional HAZ-###)
│   ├── 04-architecture-and-icd.md         # ARCH-###, ICD-###, ADR-###, third-party wrappers
│   ├── 05-technical-guide.md              # GUIDE-### (toolchain, coding std, CI, env manifest)
│   ├── 06-timeline-and-milestones.md      # MS-###, WBS, critical path, tracking
│   ├── 07-detailed-design-spec.md         # LLR-###, DES-###, DER-###, CFG-###
│   ├── 08-verification-plan.md            # V&V plan & test specs (UT/IT/ST/AT-###)
│   ├── 09-verification-report.md          # VR-###, coverage, product/env manifests, process audit
│   ├── rfcs/                              # RFC-### proposals socialized before branching
│   └── rtm.csv                            # Master Bidirectional Traceability Matrix
├── tickets/                               # BACKLOG.md + TKT-###-<slug>.md
├── spikes/                                # Quarantined de-risk prototypes (never shipped)
├── config/                                # Versioned parameter/config data (CFG-###)
├── src/                                   # Production code with @trace annotations
└── tests/{unit,integration,system,acceptance}/
```

---

## Reference Guides (Load On Demand)

- **Review Checklists, Coding Discipline, Dependencies, Config Data & Release Manifests**:
  [`references/engineering-and-review-standards.md`](./references/engineering-and-review-standards.md)
- **Phase Entry/Exit Criteria & Milestone Gates**:
  [`references/v-model-lifecycle.md`](./references/v-model-lifecycle.md)
- **Traceability IDs, `@trace` Syntax & RTM Schema**:
  [`references/traceability-schema.md`](./references/traceability-schema.md)
- **V&V Strategy, Coverage, Built-Artifact Testing & Independence**:
  [`references/verification-and-validation.md`](./references/verification-and-validation.md)

---

## Step-by-Step Execution Procedure

### Phase 0: Initialization & Project Plan
1. Confirm scope, target runtime/platform, rigor tier (`Standard` default or
   `High-Criticality`), coverage targets, gate cadence (small projects may
   combine adjacent gates if recorded), and ticket tracker mode.
2. Scaffold directories (`docs/v-model/rfcs/`, `tickets/`, `spikes/`, `src/`,
   `tests/{unit,integration,system,acceptance}`, and `config/` if used).
3. Initialize `docs/v-model/00-project-plan.md` from
   [`resources/templates/00-project-plan.md`](./resources/templates/00-project-plan.md)
   and `docs/v-model/rtm.csv` from
   [`resources/templates/11-rtm.csv`](./resources/templates/11-rtm.csv).

### Phase 1: Concept of Operations & System Requirements (`SYS-REQ-###`)
1. Author `docs/v-model/01-conops-and-system-reqs.md` using
   [`resources/templates/01-conops-and-system-requirements.md`](./resources/templates/01-conops-and-system-requirements.md).
2. Capture operational scenarios, modes/states, actors, external interfaces,
   and performance/resource budgets.
3. Write numbered `SYS-REQ-###` statements using clear **"shall"** phrasing,
   measurable acceptance criteria, and a Verification Method (`Test`,
   `Analysis`, `Inspection`, or `Demonstration`).
4. **Gate — SRR**: Review using the Requirements Checklist in
   `references/engineering-and-review-standards.md`.

### Phase 2: Software Requirements Specification (`HLR-###`, optional `SSR-###`)
1. Author `docs/v-model/02-software-requirements-spec.md` using
   [`resources/templates/02-software-requirements-spec.md`](./resources/templates/02-software-requirements-spec.md).
2. Decompose every software-allocated `SYS-REQ-###` into atomic `HLR-###`
   (and `SSR-###` for critical fault-handling/safety requirements if needed),
   each with `Traces-To`, `Verification-Method`, and quantitative
   `Acceptance-Criteria`.
3. Update `docs/v-model/rtm.csv`.
4. **Gate — SwRR**: Confirm zero orphan HLRs, zero unallocated `SYS-REQ`s, and
   pass the Requirements Review Checklist.

### Phase 3: De-Risk Planning & Technical Spikes (`RSK-###`, `SPIKE-###`, optional `HAZ-###`)
1. Author `docs/v-model/03-derisk-and-hazard-plan.md` using
   [`resources/templates/03-derisk-and-hazard-plan.md`](./resources/templates/03-derisk-and-hazard-plan.md).
2. Score technical, integration, performance, dependency, and schedule risks
   (`RSK-###`) with owners, early-warning triggers, mitigations, and
   contingencies. Add Failure Mode / Hazard items (`HAZ-###`) for
   high-criticality failure conditions and link each to mitigating requirements.
3. Run time-boxed **De-Risk Spikes (`SPIKE-###`)** inside `spikes/<SPIKE-ID>/`
   to retire high-impact unknowns before locking architecture. Record empirical
   findings back in `03-derisk-and-hazard-plan.md`.

### Phase 4: Architecture Design, ICDs & Dependency Isolation (`ARCH-###`, `ICD-###`, `ADR-###`)
1. Author `docs/v-model/04-architecture-and-icd.md` using
   [`resources/templates/04-architecture-and-icd.md`](./resources/templates/04-architecture-and-icd.md).
2. Define components (`ARCH-###`), isolation/concurrency boundaries, resource
   and latency budgets, and fault detection/recovery behavior.
3. Define every internal, external, and **third-party/legacy dependency**
   boundary in `ICD-###`: schemas, units, serialization, rates, error codes,
   and timeouts. Isolate third-party/legacy dependencies behind explicit
   interfaces, pin versions, verify used behaviors, and audit known errata.
4. Capture major trade-offs in `ADR-###` and flag derived requirements as
   `DER-###` with impact rationale.
5. **Gate — PDR**: Review against the Design & Architecture Checklist.

### Phase 5: Technical Guide (`GUIDE-###`)
1. Author `docs/v-model/05-technical-guide.md` using
   [`resources/templates/05-technical-guide.md`](./resources/templates/05-technical-guide.md).
2. Pin exact toolchain, runtime, OS, static-analyzer, and test-harness versions
   (forming the reproducible **Build & Verification Environment Manifest**).
3. Define coding standards, static checks, error/numeric/memory rules, `@trace`
   syntax, configuration data validation rules, and exact local/CI/target build
   and verification commands.

### Phase 6: Timeline Planning & Issue Ticket Tracking (`MS-###`, `TKT-###`)
1. Author `docs/v-model/06-timeline-and-milestones.md` using
   [`resources/templates/06-timeline-and-milestones.md`](./resources/templates/06-timeline-and-milestones.md)
   with milestones (`MS-###`), WBS, critical path, de-risk buffers, and
   dedicated V&V time.
2. Create traceable tickets (`TKT-###`) from
   [`resources/templates/07-issue-ticket.md`](./resources/templates/07-issue-ticket.md)
   and track them in `tickets/BACKLOG.md` (or synced tracker) with `Traces-To`,
   `Milestone`, `Depends-On`, DoR, DoD, and `Verification Evidence`.

### Phase 7: Detailed Design, LLRs & Config Specs (`LLR-###`, `DES-###`, `DER-###`, `CFG-###`)
1. Author `docs/v-model/07-detailed-design-spec.md` using
   [`resources/templates/08-detailed-design-spec.md`](./resources/templates/08-detailed-design-spec.md).
2. Decompose `HLR`/`ARCH`/`ICD` into directly unit-testable `LLR-###` and
   `DES-###` (state machines, algorithms, bounds, units, error paths) plus
   `CFG-###` specifications for any external configuration/parameter data files
   that alter behavior (schema, valid ranges, checksums/versioning).
3. Flag derived LLRs as `DER-###` with impact rationale; update `rtm.csv`.
4. **Gate — CDR**: Verify every `LLR` and `CFG` is unambiguous and testable
   against the Design Review Checklist.

### Phase 8: Pre-Branch RFC & Traceable Implementation (`RFC-###`, `SRC`, `CFG`)
1. **Pre-Branch RFC Gate**: Before creating a git branch and committing
   changes, confirm `TKT-###` is `READY`, upstream `LLR`/`DES` are baselined,
   and an `RFC-###` (`docs/v-model/rfcs/RFC-###-<slug>.md`) has been **created,
   socialized, and aligned** with reviewers/stakeholders.
2. Open the branch and implement production code (`src/`) and versioned
   parameter/config data (`config/`) strictly matching `05-technical-guide.md`,
   `DES-###`, and the approved `RFC-###`.
3. Tag every source module (and config data artifact, where supported) with
   `@trace LLR-###, ARCH-###, DES-###` (or `@trace-exempt <reason>` for purely
   non-behavioral boilerplate). Avoid dead or untraceable code.
4. Run build warnings, linters, type checks, static analysis, and config schema
   validators; commit with `RFC:`, `Ticket:`, and `Traces-To:` trailers.
5. Complete the **Code Review Checklist** before merging (independent reviewer
   for `High-Criticality`).

### Phase 9: Unit, Config Data & Coverage Verification (`UT-###` <-> `LLR-###`, `CFG-###`)
1. Author `docs/v-model/08-verification-plan.md` using
   [`resources/templates/09-verification-plan-and-test-spec.md`](./resources/templates/09-verification-plan-and-test-spec.md)
   (draft test specs alongside left-leg phases where possible).
2. Implement requirements-based unit tests (`UT-###`) in `tests/unit/` covering
   normal range, boundaries, robustness/invalid inputs, state transitions, and
   `CFG-###` parameter validation—tagged `@trace UT-###, LLR-###`.
3. **Review the Tests Themselves**: Run the Test Review Checklist in
   `references/engineering-and-review-standards.md` to confirm tests verify the
   requirement (not implementation quirks) and catch real faults.
4. Measure coverage against `00-project-plan.md` and resolve gaps via the
   4-bucket method (add missing test, add missing `DER`/`LLR`, delete dead
   code, or document justified defensive branches).

### Phase 10: Integration & Built-Artifact Verification (`IT-###` <-> `ARCH-###`, `ICD-###`)
1. Execute integration tests (`IT-###`) in `tests/integration/` covering module
   interactions, `ICD-###` contracts, third-party wrapper boundaries, data &
   control flow, concurrency, and resource/latency ceilings (`@trace IT-###,
   ARCH-###, ICD-###`).
2. **Verify the Built Artifact**: Run integration/system checks against the
   actual compiled/packaged release artifact in a target-representative
   environment (not just host unit mocks), documenting any host-vs-target
   differences and verifying compiler/build-introduced behavior on critical paths.
3. **Gate — TRR**: Confirm `IT-###` pass, `ST`/`AT` procedures are reviewed,
   and test environments match the release candidate.

### Phase 11: System Verification (`ST-###` <-> `HLR-###`)
1. Run all `ST-###` verification cases (`Test`, `Analysis`, `Inspection`,
   `Demonstration`) against every `HLR-###` (and any `SSR-###`/`HAZ-###`),
   tagging tests `@trace ST-###, HLR-###`.
2. Open a traceable defect ticket (`TKT-###`) for any failure before fixing,
   and re-run impacted regressions.

### Phase 12: Acceptance Validation, Release Manifests & Process Assurance (`AT-###`, `VR-###`)
1. Execute `AT-###` against `SYS-REQ-###` and `ConOps` scenarios on the built
   release artifact in a representative operational environment.
2. Complete `docs/v-model/09-verification-report.md` from
   [`resources/templates/10-verification-report.md`](./resources/templates/10-verification-report.md),
   including:
   - All `VR-###` results (independently reviewed for hidden workarounds)
   - Coverage, static analysis, and config validation summaries
   - **Product Configuration Manifest** (exact hashes/versions of shipped code,
     config data, docs, and built artifacts)
   - **Build & Verification Environment Manifest** (exact toolchain, runtime,
     OS, dependency lockfiles, and test-tool versions for reproducibility)
   - **Process Assurance Sign-Off** (confirming all planned gates, RFCs,
     reviews, deviations, and defects were completed per `00-project-plan.md`)
3. Update `docs/v-model/rtm.csv` and run the bidirectional traceability audit:
   ```bash
   python3 <skill-dir>/scripts/verify_traceability.py \
     --root . \
     --strict \
     --require-verified \
     --format markdown
   ```
4. **Gate — FCA / PCA / Release**: Zero audit errors, manifests match the
   tagged build, process assurance checklist passed, and release tickets closed.

---

## Brownfield Adoption

1. Freeze a baseline commit and select a rigor tier.
2. Backfill `SYS-REQ`, `HLR`, `ARCH`/`ICD`, `LLR`, and `CFG` from existing
   behavior, marking inferred items `[INFERRED — NEEDS REVIEW]`.
3. Log legacy debt and unverified dependencies as `RSK-###`, add `@trace` tags,
   audit gaps with `verify_traceability.py`, and close them via `RFC` + `TKT`.

---

## Completion Checklist

- [ ] Rigor tier, CM/RFC policy, and coverage targets set in `00-project-plan.md`
- [ ] All V-Model docs, `CFG-###` specs (if used), `rtm.csv`, and tickets current
- [ ] Every change had an `RFC-###` created, socialized, and aligned before branching
- [ ] Requirements, Design, Code, Test, and Process Assurance checklists passed
- [ ] Third-party/legacy dependencies pinned, isolated via `ICD-###`, and verified
- [ ] Built artifact and configuration data verified in target-representative env
- [ ] `src/` has zero untraced files, zero dead code, and zero `spikes/` references
- [ ] `verify_traceability.py --root . --strict --require-verified` exits `0`
- [ ] `09-verification-report.md` records `VR-###` results and reproducible Product + Environment manifests
