# V-Model Lifecycle & Milestone Gate Reference

This reference defines entry criteria, activities, deliverables, and milestone
gate checklists for every phase of the V-Model lifecycle. Items labeled
*(optional / safety overlay)* apply only when relevant to the system or when
the user selects `High-Assurance` or `Aerospace Overlay` in `00-project-plan.md`.
On smaller `Standard` projects, adjacent gates (e.g., `SRR`+`SwRR`, `PDR`+`CDR`)
may be merged as long as every artifact stays baselined and traceable.

---

## 1. Parallel Left-Leg / Right-Leg Pairing

A key discipline of high-assurance V-Model development is **drafting
verification criteria on the left leg** while requirements and designs are fresh
in mind, then **executing them on the right leg**:

| Left-Leg Phase | Paired Right-Leg Phase | Primary Trace Pair |
| :--- | :--- | :--- |
| Phase 1: ConOps & System Reqs | Phase 12: Acceptance Validation | `SYS-REQ` <-> `AT` |
| Phase 2: SW Reqs & Safety Reqs | Phase 11: System Verification | `HLR` / `SSR` <-> `ST` |
| Phase 3: De-Risk & Hazard Plan | Phase 11 & 12: Hazard Mitigation Verification | `HAZ` / `RSK` <-> `SSR` / `ST` / `AT` |
| Phase 4: Architecture & ICD | Phase 10: Integration Verification | `ARCH` / `ICD` <-> `IT` |
| Phase 7: Detailed Design & LLRs | Phase 9: Unit Verification & Coverage | `LLR` / `DES` <-> `UT` |

---

## 2. Phase-by-Phase Entry, Execution & Exit Criteria

### Phase 0: Initialization & Project Plan
- **Entry**: Stakeholder problem statement or charter.
- **Deliverables**: `00-project-plan.md`, workspace directories, empty `rtm.csv`,
  `tickets/BACKLOG.md`.
- **Exit Criteria**: Assurance Profile selected (`Standard`, `High-Assurance`,
  or `Aerospace Overlay`), any applicable standards noted, CM branching and
  review policy agreed, milestone calendar drafted.

### Phase 1: ConOps & System Requirements (`SYS-REQ-###`)
- **Entry**: Approved Project Plan (`00-project-plan.md`).
- **Activities**:
  - Define operational modes, mission phases, actors, external systems,
    environmental envelope, and non-functional budgets (latency, throughput,
    memory, power, availability, MTBF).
  - Author atomic `SYS-REQ-###` requirements with quantitative acceptance
    criteria and verification method (`Test` / `Analysis` / `Inspection` /
    `Demonstration`).
  - Draft high-level Acceptance Validation scenarios (`AT-###` outlines).
- **Gate — System Requirements Review (SRR)**:
  - [ ] Every operational mode and failure/abort mode is covered.
  - [ ] Every `SYS-REQ-###` uses unambiguous "shall" language with measurable
        tolerances and units.
  - [ ] No conflicting or duplicate system requirements.
  - [ ] Stakeholder sign-off recorded; baseline tagged (`baseline-srr-*`).

### Phase 2: Software Requirements Planning (`HLR-###`, `SSR-###`)
- **Entry**: Passed SRR baseline.
- **Activities**:
  - Allocate `SYS-REQ-###` to software and decompose into `HLR-###` (functional,
    performance, interface, operational) and `SSR-###` (safety/FDIR).
  - Specify inputs, processing rules, outputs, timing constraints, error
    responses, and boundary conditions.
  - Populate `rtm.csv` with `SYS-REQ` <-> `HLR`/`SSR` links.
  - Draft System Verification (`ST-###`) outlines.
- **Gate — Software Requirements Review (SwRR)**:
  - [ ] 100% of software-allocated `SYS-REQ-###` decompose into >= 1 `HLR`/`SSR`.
  - [ ] 0 orphan `HLR`/`SSR` (every one traces to `SYS-REQ` or `HAZ`).
  - [ ] Every requirement is atomic, verifiable, and free of implementation
        bias (specifies *what*, not *how*).
  - [ ] `verify_traceability.py` passes Phase 2 checks; baseline tagged.

### Phase 3: De-Risk Planning & Technical Spikes (`RSK-###`, `SPIKE-###`, optional `HAZ-###`)
- **Entry**: Baselined `HLR-###` (and any `SSR-###`; may overlap late Phase 2).
- **Activities**:
  - Build Risk Register (`RSK-###`) covering technical, schedule, toolchain,
    hardware/API availability, performance, and third-party dependency risks.
  - Define and execute time-boxed **De-Risk Spikes (`SPIKE-###`)** in
    `spikes/<SPIKE-ID>/` for all High/Critical technical unknowns.
  - Document objective pass/fail outcomes of each spike and translate learnings
    into architectural constraints or `ADR-###`.
  - *(Optional / safety overlay)*: Perform Preliminary Hazard Analysis
    (`HAZ-###`), assign severity, identify causes, and trace to mitigating
    `SSR-###` (feeding new `SSR-###` back into Phase 2 if gaps emerge).
- **Exit Criteria**:
  - [ ] Every High/Critical `RSK-###` has an active mitigation owner, trigger,
        contingency, and (if technical) completed `SPIKE-###`.
  - [ ] Zero spike files exist inside `src/`.
  - [ ] *(If `HAZ-###` are defined)*: Every hazard maps to >= 1 mitigating
        `SSR-###`/`HLR-###`/`ARCH-###`.

### Phase 4: Architecture Design & Interface Control (`ARCH-###`, `ICD-###`, `ADR-###`)
- **Entry**: Passed SwRR + critical de-risk spikes completed.
- **Activities**:
  - Partition software into cohesive components (`ARCH-###`) with explicit
    responsibility boundaries, criticality levels, and isolation mechanisms.
  - Define execution model: tasks/threads, priorities, periods, synchronization
    primitives (lock-free/priority-inheritance), watchdog supervision, and WCET
    + RAM/stack budgets per component.
  - Specify every external and internal interface (`ICD-###`): struct/message
    layouts, field types, physical units, valid ranges, byte order, rate,
    checksum/CRC, and timeout/error behavior.
  - Record key architectural trade-offs in `ADR-###`.
  - Draft Integration Verification (`IT-###`) outlines.
- **Gate — Preliminary Design Review (PDR)**:
  - [ ] 100% of `HLR-###` and `SSR-###` allocated to `ARCH-###`/`ICD-###`.
  - [ ] All derived architectural requirements (`DER-###`) documented with
        rationale *(and safety impact assessment if using safety overlay)*.
  - [ ] Resource/timing budgets sum within system limits with safety margin.
  - [ ] FDIR strategy covers all identified single-point failures.
  - [ ] Baseline tagged (`baseline-pdr-*`).

### Phase 5: Technical Guide Creation (`GUIDE-###`)
- **Entry**: Passed PDR (core language, toolchain, and architecture fixed).
- **Activities**:
  - Pin exact compiler, interpreter, SDK, build tool, linter, static analyzer,
    and test framework versions (lockfiles / container digests).
  - Document coding standard rules, forbidden constructs, defensive programming
    idioms, error propagation patterns, and `@trace` comment syntax.
  - Document exact build, lint, static-analysis, test, coverage, and
    traceability-audit commands so any human or agent achieves bit-reproducible
    or deterministic builds.
- **Exit Criteria**:
  - [ ] Clean build and empty/smoke test harness execute reproducibly from the
        commands in `05-technical-guide.md`.
  - [ ] CI / pre-commit verification gates configured or scripted.

### Phase 6: Timeline Planning & Issue Ticket Creation/Tracking (`MS-###`, `TKT-###`)
- **Entry**: Passed PDR + Technical Guide ready.
- **Activities**:
  - Build WBS and milestone schedule (`MS-###`) aligned with V-Model gates
    (`SRR`, `SwRR`, `PDR`, `CDR`, `TRR`, `FCA/PCA`, `Release`).
  - Identify critical path, external hardware/vendor dependencies, de-risk
    buffers, and dedicated V&V effort *(for example, 40–60% is typical when
    targeting safety-critical DAL A–C programs; scale to project risk in
    `Standard` mode)*.
  - Break all remaining design, implementation, test, and audit work into
    atomic tickets (`TKT-###`) in `tickets/` (and/or synced external tracker).
  - Enforce mandatory ticket metadata: `Traces-To`, `Milestone`, `Depends-On`,
    `DoR`, `DoD`, and `Verification-Evidence`.
- **Exit Criteria**:
  - [ ] Every `ARCH-###`, `HLR-###`, `SSR-###`, and open `RSK-###` mitigation
        is covered by one or more scheduled `TKT-###`.
  - [ ] Critical path has no circular dependencies (`Depends-On` forms a DAG).

### Phase 7: Detailed Design & Low-Level Requirements (`LLR-###`, `DES-###`, `DER-###`)
- **Entry**: Passed PDR, Technical Guide complete, design `TKT-###` ready.
- **Activities**:
  - Decompose `HLR`/`SSR` + `ARCH`/`ICD` into testable Low-Level Requirements
    (`LLR-###`) and module-level Detailed Design (`DES-###`): exact state
    machines, pseudocode/equations, data invariants, boundary handling, and
    failure modes.
  - Explicitly mark derived LLRs as `DER-###` and complete Safety Impact
    Assessment.
  - Draft Unit Verification (`UT-###`) test cases from `LLR-###`.
- **Gate — Critical Design Review (CDR)**:
  - [ ] 100% of `HLR`/`SSR` and `ARCH`/`ICD` decomposed into `LLR`/`DES`.
  - [ ] Every `LLR` is directly implementable and unit-testable without
        ambiguity.
  - [ ] All `DER-###` documented with rationale *(and signed Safety Impact
        Assessments if using safety overlay)*.
  - [ ] `rtm.csv` updated; baseline tagged (`baseline-cdr-*`).

### Phase 8: Implementation (`SRC`)
- **Entry**: Passed CDR for target component; active `TKT-###` in `READY`
  state; **`RFC-###` created, socialized with stakeholders/reviewers, and
  aligned before creating a branch and committing changes**.
- **Activities**:
  - Open the working branch only after the corresponding `RFC-###` has been
    socialized and blocking feedback resolved.
  - Implement production modules in `src/` strictly matching `DES-###`,
    `LLR-###`, `RFC-###`, and `05-technical-guide.md`.
  - Annotate all files and public/critical functions with `@trace <IDs>`.
  - Run compiler warnings-as-errors + static analysis + formatting checks.
  - Commit referencing `RFC-###`, `TKT-###`, and `LLR-###`; perform formal code
    review (independent reviewer for DAL A–B).
- **Exit Criteria**:
  - [ ] Zero static analysis errors or unwaived warnings.
  - [ ] 100% of production modules carry valid `@trace` links to `LLR`/`DES`.
  - [ ] Code review checklist passed and recorded on `TKT-###`.

### Phase 9: Unit Verification & Structural Coverage (`UT-###`)
- **Entry**: Implemented & reviewed module; `UT-###` test specs from `08-verification-plan.md`.
- **Activities**:
  - Execute requirements-based unit tests (normal, boundary, robustness, fault
    injection) tagged `@trace UT-###, LLR-###`.
  - Measure code coverage against the target declared in `00-project-plan.md`
    *(Statement / Decision / MC/DC if using the Aerospace Overlay)*.
  - Resolve coverage gaps (missing test vs. missing LLR vs. dead code vs.
    documented defensive/deactivated code).
  - Record results as `VR-###` in `09-verification-report.md`.
- **Exit Criteria**:
  - [ ] 100% of `LLR-###` verified by passing `UT-###`.
  - [ ] Structural coverage meets or exceeds DAL threshold.
  - [ ] Zero open critical/high unit defects.

### Phase 10: Integration Verification (`IT-###`)
- **Entry**: Unit-verified components ready for assembly.
- **Activities**:
  - Verify all `ARCH-###` interactions and `ICD-###` contracts (data coupling,
    control coupling, message framing, timeouts, scheduling/WCET, memory
    ceilings, partitioning, and FDIR fault isolation).
  - Execute in the environments relevant to the project (local/CI integration
    harness, and SIL/PIL/HIL when targeting embedded or aerospace systems).
- **Gate — Test Readiness Review (TRR)**:
  - [ ] All integration tests (`IT-###`) pass and results are logged (`VR-###`).
  - [ ] Formal System & Acceptance test procedures (`ST-###`, `AT-###`) are
        reviewed and baselined.
  - [ ] Test environment/hardware/simulators calibrated and configuration-logged.
  - [ ] All blocking PRs/defects closed or formally dispositioned.

### Phase 11: System Verification (`ST-###`)
- **Entry**: Passed TRR; frozen release-candidate software baseline.
- **Activities**:
  - Execute every `ST-###` (Test, Analysis, Inspection, Demonstration) covering
    100% of `HLR-###`, `SSR-###`, and `HAZ-###` mitigations.
  - Log any failure immediately as a Problem Report (`TKT-###`); never silently
    patch and re-run without change control and regression analysis.
- **Exit Criteria**:
  - [ ] 100% of `HLR-###`, `SSR-###`, and `HAZ-###` verified `PASS` with
        recorded `VR-###` evidence.

### Phase 12: Acceptance Validation & Certification Package (`AT-###`, `VR-###`, `SAS`)
- **Entry**: Passed System Verification (`ST-###`).
- **Activities**:
  - Execute `AT-###` end-to-end mission/operational validation against `ConOps`
    and `SYS-REQ-###`.
  - Complete `09-verification-report.md` (including Software Accomplishment
    Summary, coverage tables, static analysis summaries, build hashes, and open
    anomaly disposition).
  - Run `verify_traceability.py --root . --strict --require-verified` (adding
    `--safety-critical` when using `High-Assurance` or `Aerospace Overlay`) and
    archive its audit output.
- **Gate — FCA / PCA / RRR (Functional & Physical Configuration Audits, Release Readiness Review)**:
  - [ ] **FCA**: All functional and safety requirements verified and validated
        with zero traceability gaps.
  - [ ] **PCA**: As-built source tree, build outputs, checksums, and docs match
        the release baseline exactly.
  - [ ] **RRR**: All `TKT-###` tickets closed or formally deferred with safety
        sign-off; release tag created.
