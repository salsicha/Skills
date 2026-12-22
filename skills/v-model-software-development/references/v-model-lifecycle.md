# V-Model Lifecycle & Milestone Gate Reference

This reference defines entry criteria, activities, deliverables, and exit gate
checklists for every phase of the V-Model lifecycle. On smaller `Standard`
projects, adjacent gates (e.g., `SRR`+`SwRR` or `PDR`+`CDR`) may be combined
if documented in `00-project-plan.md`, provided all artifacts remain baselined
and traceable.

---

## 1. Parallel Left-Leg / Right-Leg Pairing

Draft verification criteria on the left leg while specifications are fresh,
then execute and audit them on the right leg:

| Left-Leg Phase | Paired Right-Leg Phase | Primary Trace Pair |
| :--- | :--- | :--- |
| Phase 1: ConOps & System Reqs | Phase 12: Acceptance Validation | `SYS-REQ` <-> `AT` |
| Phase 2: SW Reqs & Critical Reqs | Phase 11: System Verification | `HLR` / `SSR` <-> `ST` |
| Phase 3: De-Risk & Failure Plan | Phase 11 & 12: Mitigation Verification | `HAZ` / `RSK` <-> `SSR` / `ST` / `AT` |
| Phase 4: Architecture & ICD | Phase 10: Integration & Built-Artifact V&V | `ARCH` / `ICD` <-> `IT` |
| Phase 7: Detailed Design, LLRs & Config | Phase 9: Unit, Config & Coverage V&V | `LLR` / `DES` / `CFG` <-> `UT` |

---

## 2. Phase-by-Phase Entry, Execution & Exit Criteria

### Phase 0: Initialization & Project Plan
- **Entry**: Stakeholder problem statement or charter.
- **Deliverables**: `00-project-plan.md`, workspace directories, empty `rtm.csv`,
  `tickets/BACKLOG.md`.
- **Exit Criteria**: Rigor tier (`Standard` or `High-Criticality`) selected,
  coverage targets, CM/RFC policy, and review checklists agreed, milestone
  calendar drafted.

### Phase 1: ConOps & System Requirements (`SYS-REQ-###`)
- **Entry**: Approved Project Plan (`00-project-plan.md`).
- **Activities**:
  - Define operational modes, user/mission scenarios, actors, external systems,
    and non-functional budgets (latency, throughput, memory, availability).
  - Author atomic `SYS-REQ-###` requirements with quantitative acceptance
    criteria and Verification Method (`Test` / `Analysis` / `Inspection` /
    `Demonstration`).
  - Draft Acceptance Validation (`AT-###`) outlines.
- **Gate — System Requirements Review (SRR)**:
  - [ ] Requirements Review Checklist passed (`engineering-and-review-standards.md`).
  - [ ] Every operational mode and failure/recovery mode is covered.
  - [ ] Zero conflicting or duplicate system requirements.
  - [ ] Baseline tagged (`baseline-srr-*`).

### Phase 2: Software Requirements Planning (`HLR-###`, optional `SSR-###`)
- **Entry**: Passed SRR baseline.
- **Activities**:
  - Allocate `SYS-REQ-###` to software and decompose into `HLR-###` (and
    `SSR-###` for critical fault-handling/safety requirements if applicable).
  - Specify inputs, processing rules, outputs, timing bounds, and error
    responses.
  - Populate `rtm.csv` with `SYS-REQ` <-> `HLR`/`SSR` links and draft `ST-###`
    outlines.
- **Gate — Software Requirements Review (SwRR)**:
  - [ ] 100% of software-allocated `SYS-REQ-###` decompose into >= 1 `HLR`/`SSR`.
  - [ ] 0 orphan `HLR`/`SSR` (every one traces to `SYS-REQ` or `HAZ`).
  - [ ] Requirements Review Checklist passed; `verify_traceability.py` clean.

### Phase 3: De-Risk Planning & Technical Spikes (`RSK-###`, `SPIKE-###`, optional `HAZ-###`)
- **Entry**: Baselined `HLR-###` (may overlap late Phase 2).
- **Activities**:
  - Build Risk Register (`RSK-###`) covering technical, integration, latency,
    third-party dependency/errata, security, and schedule risks.
  - *(High-Criticality / where applicable)*: Catalog critical failure modes or
    hazards (`HAZ-###`) and trace each to mitigating `SSR-###`/`HLR-###`.
  - Run time-boxed **De-Risk Spikes (`SPIKE-###`)** inside `spikes/<SPIKE-ID>/`
    for high-impact technical unknowns and record empirical pass/fail outcomes.
- **Exit Criteria**:
  - [ ] Every High/Critical `RSK-###` has an owner, trigger, mitigation,
        contingency, and (if technical) completed `SPIKE-###`.
  - [ ] Every defined `HAZ-###` traces to >= 1 mitigating `SSR`/`HLR`/`ARCH`.
  - [ ] Zero spike files exist inside `src/`.

### Phase 4: Architecture Design, ICDs & Dependency Isolation (`ARCH-###`, `ICD-###`, `ADR-###`)
- **Entry**: Passed SwRR + critical de-risk spikes completed.
- **Activities**:
  - Partition software into cohesive components (`ARCH-###`) with explicit
    isolation boundaries, concurrency model, resource/latency budgets, and
    fault-handling strategy.
  - Specify internal, external, and **third-party/legacy dependency**
    interfaces (`ICD-###`): schemas, types, units, byte order/encoding, rates,
    integrity checks, and timeout/error behavior.
  - Record key architectural trade-offs in `ADR-###` and derived requirements
    in `DER-###` (with impact rationale).
  - Draft Integration Verification (`IT-###`) outlines.
- **Gate — Preliminary Design Review (PDR)**:
  - [ ] Architecture & Design Review Checklist passed.
  - [ ] 100% of `HLR`/`SSR` allocated to `ARCH`/`ICD`.
  - [ ] Third-party/legacy dependencies isolated behind `ICD-###` wrappers.
  - [ ] Resource/latency budgets fit system limits with margin; baseline tagged.

### Phase 5: Technical Guide Creation (`GUIDE-###`)
- **Entry**: Passed PDR (core language, toolchain, and architecture fixed).
- **Activities**:
  - Pin exact compiler, runtime, OS, build tool, lockfiles, linter, static
    analyzer, and test/coverage tool versions (**Build & Verification
    Environment Manifest** baseline).
  - Document coding standards, error/numeric/memory rules, `@trace` syntax,
    `config/` validation commands, and reproducible local/CI/target build &
    test commands.
- **Exit Criteria**:
  - [ ] Clean build and smoke test harness execute reproducibly from the
        commands in `05-technical-guide.md`.
  - [ ] CI verification gates configured or scripted.

### Phase 6: Timeline Planning & Issue Ticket Tracking (`MS-###`, `TKT-###`)
- **Entry**: Passed PDR + Technical Guide ready.
- **Activities**:
  - Build WBS and milestone schedule (`MS-###`) aligned with V-Model gates,
    identifying critical path, external dependencies, de-risk buffers, and
    dedicated V&V effort (typically 25–35% for `Standard`; 40–50%+ for
    `High-Criticality`).
  - Decompose work into traceable tickets (`TKT-###`) in `tickets/` (or synced
    tracker) with `Traces-To`, `Milestone`, `Depends-On`, DoR (including
    socialized `RFC-###`), DoD, and `Verification-Evidence`.
- **Exit Criteria**:
  - [ ] Every `ARCH`, `HLR`/`SSR`, `CFG`, and open `RSK` mitigation maps to
        scheduled `TKT-###` tickets.
  - [ ] `Depends-On` forms a clean DAG (zero cycles).

### Phase 7: Detailed Design, LLRs & Config Specs (`LLR-###`, `DES-###`, `DER-###`, `CFG-###`)
- **Entry**: Passed PDR, Technical Guide complete, design `TKT-###` ready.
- **Activities**:
  - Decompose `HLR`/`SSR` + `ARCH`/`ICD` into unit-testable `LLR-###` and
    `DES-###` (state transitions, algorithms, bounds, units, failure paths).
  - Define `CFG-###` schemas, valid ranges, invariants, and checksums for any
    parameter/configuration data files in `config/`.
  - Flag derived LLRs as `DER-###` with impact rationale; draft `UT-###` specs.
- **Gate — Critical Design Review (CDR)**:
  - [ ] Design Review Checklist passed.
  - [ ] 100% of `HLR`/`SSR`/`ARCH`/`ICD` decomposed into `LLR`/`DES`/`CFG`.
  - [ ] `rtm.csv` updated; baseline tagged (`baseline-cdr-*`).

### Phase 8: Pre-Branch RFC & Traceable Implementation (`RFC-###`, `SRC`, `CFG`)
- **Entry**: Passed CDR for target component; active `TKT-###` in `READY`
  state; **`RFC-###` created, socialized with stakeholders/reviewers, and
  aligned before creating a branch and committing changes**.
- **Activities**:
  - Open the working branch only after the corresponding `RFC-###` has been
    socialized and blocking feedback resolved.
  - Implement production modules in `src/` and versioned parameter data in
    `config/` matching `DES-###`, `LLR-###`, `CFG-###`, `RFC-###`, and
    `05-technical-guide.md`.
  - Annotate production files and key symbols with `@trace <IDs>`.
  - Run warnings-as-errors build, static analysis, formatting, and config
    schema checks.
  - Commit referencing `RFC-###`, `TKT-###`, and `LLR-###`; complete the Code
    Review Checklist (independent reviewer for `High-Criticality`).
- **Exit Criteria**:
  - [ ] Zero static analysis errors or unwaived warnings.
  - [ ] 100% of production files (and tracked config files) carry valid trace
        links.
  - [ ] Code Review Checklist passed and recorded on `TKT-###`.

### Phase 9: Unit, Config Data & Coverage Verification (`UT-###`)
- **Entry**: Reviewed module & config data; `UT-###` specs in `08-verification-plan.md`.
- **Activities**:
  - Execute requirements-based unit tests (normal, boundary, robustness/fault
    injection, and `CFG-###` valid/invalid parameter tests) tagged `@trace
    UT-###, LLR-###`.
  - Run the **Test Review Checklist** (`engineering-and-review-standards.md`)
    confirming tests truly verify requirements rather than code quirks.
  - Measure coverage against `00-project-plan.md` and resolve gaps cleanly
    (missing test, missing `DER`/`LLR`, dead code removal, or documented
    defensive code).
  - Record passing results as `VR-###` in `09-verification-report.md`.
- **Exit Criteria**:
  - [ ] 100% of `LLR-###` and `CFG-###` verified by passing `UT-###`.
  - [ ] Coverage meets project target; zero open blocking unit defects.

### Phase 10: Integration & Built-Artifact Verification (`IT-###`)
- **Entry**: Unit-verified components ready for assembly.
- **Activities**:
  - Verify all `ARCH-###` interactions, `ICD-###` contracts, third-party
    wrapper boundaries, data/control coupling, concurrency, and latency/memory
    ceilings.
  - **Built-Artifact Verification**: Execute integration checks against the
    actual compiled/packaged build artifact in a target-representative
    environment (documenting any host-vs-target differences).
- **Gate — Test Readiness Review (TRR)**:
  - [ ] All `IT-###` pass and results are logged (`VR-###`).
  - [ ] Formal `ST-###` and `AT-###` procedures reviewed via Test Checklist.
  - [ ] Target-representative test environment pinned and ready.
  - [ ] All blocking defects closed or formally dispositioned.

### Phase 11: System Verification (`ST-###`)
- **Entry**: Passed TRR; frozen release-candidate build artifact.
- **Activities**:
  - Execute every `ST-###` (`Test`, `Analysis`, `Inspection`, `Demonstration`)
    covering 100% of `HLR-###` (and any `SSR-###`/`HAZ-###`).
  - Open a formal defect `TKT-###` for any failure before patching, and re-run
    impacted regression tests.
- **Exit Criteria**:
  - [ ] 100% of `HLR-###` (and any `SSR`/`HAZ`) verified `PASS` with recorded
        `VR-###` evidence.

### Phase 12: Acceptance Validation, Release Manifests & Process Assurance (`AT-###`, `VR-###`)
- **Entry**: Passed System Verification (`ST-###`).
- **Activities**:
  - Execute `AT-###` end-to-end operational validation against `ConOps` and
    `SYS-REQ-###` on the actual built release artifact.
  - Complete `09-verification-report.md` including reviewed `VR-###` results,
    coverage/static summaries, **Product Configuration Manifest**, **Build &
    Verification Environment Manifest**, and **Process Assurance Checklist**.
  - Run `verify_traceability.py --root . --strict --require-verified` and
    archive its output.
- **Gate — FCA / PCA / Release**:
  - [ ] **FCA**: All requirements verified & validated with zero traceability
        gaps.
  - [ ] **PCA**: Product & Environment manifests, hashes, docs, configs, and
        `rtm.csv` match the tagged release build exactly.
  - [ ] **Process Assurance**: Process Assurance Checklist passed; all release
        `TKT-###` tickets closed; release tag created.
