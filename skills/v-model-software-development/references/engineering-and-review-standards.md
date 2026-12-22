# Engineering Standards, Review Checklists & Release Discipline

This guide consolidates high-rigor software engineering best practices used
across the V-Model lifecycle—covering structured review checklists (including
reviewing tests themselves), high-reliability coding practices, configuration
data verification, third-party dependency isolation, reproducible release
manifests, and process assurance.

---

## 1. Concrete Review Checklists

Do not rely on ad-hoc "LGTM" reviews. Apply the matching checklist at each gate
and record findings on the active `TKT-###` or review log.

### A. Requirements Review Checklist (`SYS-REQ`, `HLR`, `SSR`, `LLR`, `DER`)
- [ ] **Traceability**: Every requirement traces backward to a valid parent
      (`SYS-REQ` / `HLR` / `HAZ` / `ARCH`) or is explicitly flagged `DER-###`
      with rationale and impact review.
- [ ] **Clarity & Atomicity**: Single unambiguous **"shall"** statement; no
      bundled behaviors, vague adjectives (*"fast"*, *"user-friendly"*), or
      hidden assumptions.
- [ ] **Verifiability**: Concrete, measurable `Acceptance-Criteria` with exact
      units, tolerances, latency/resource ceilings, and an assigned
      `Verification-Method`.
- [ ] **Completeness & Consistency**: Covers normal, boundary, error, degraded,
      and recovery modes; zero contradictions with sibling requirements or
      `ICD-###` contracts.
- [ ] **Implementation Neutrality (HLRs)**: `HLR-###` specifies *what* the
      system must do without prematurely locking internal implementation tricks.

### B. Architecture & Detailed Design Review Checklist (`ARCH`, `ICD`, `DES`, `CFG`)
- [ ] **Allocation Completeness**: 100% of `HLR`/`SSR` map to `ARCH`/`ICD` and
      decompose cleanly into testable `LLR`/`DES`.
- [ ] **Interface Precision**: Every `ICD-###` pins types, units, byte order /
      encoding, valid ranges, rate/timeout expectations, and error responses.
- [ ] **Concurrency & Resource Realism**: Shared state, locking/ordering,
      timeouts, memory ceilings, and latency budgets are explicitly designed
      and feasible on the target platform.
- [ ] **Failure Isolation**: Single-component faults, malformed inputs, and
      downstream outages degrade predictably without cascading corruption.
- [ ] **Derived Requirements Captured**: Every constraint introduced by the
      design is recorded as `DER-###` and evaluated for unintended side effects.

### C. Source Code Review Checklist (`SRC`, `CFG`)
- [ ] **Spec & RFC Alignment**: Implementation matches `LLR-###`, `DES-###`,
      and the socialized `RFC-###` with zero unrequested scope creep.
- [ ] **Traceability**: Every production file carries valid `@trace` tags (or
      justified `@trace-exempt`); zero dead, unreachable, or orphaned code;
      zero imports from `spikes/`.
- [ ] **Coding & Static Discipline**: Zero unwaived compiler/linter/type-check
      warnings; adheres to `05-technical-guide.md`.
- [ ] **Boundary & Error Integrity**: All external inputs, return codes,
      overflows, `null`/`None`, `NaN`/`Inf`, and resource cleanup paths are
      handled explicitly.
- [ ] **Data & Control Flow**: Shared variables, message schemas, and cross-
      module call sequences match `ICD-###` and `DES-###` with no hidden
      aliasing or unintended side effects.

### D. Test & Verification Results Review Checklist (`UT`, `IT`, `ST`, `AT`, `VR`)
*(Especially critical when the same engineer or AI agent wrote both code and
tests.)*
- [ ] **Requirement Fidelity**: Each test derives directly from `LLR`/`ICD`/
      `HLR`/`SYS-REQ` acceptance criteria rather than mirroring internal code
      quirks or mocking away the behavior under test.
- [ ] **Edge & Fault Coverage**: Tests exercise exact boundaries (`min`, `max`,
      off-by-one), invalid/corrupted inputs, timeouts, and failure states—not
      only happy paths.
- [ ] **Assertion Strength**: Assertions check concrete outputs, state changes,
      and error codes (no vacuous checks, loose tolerances, or swallowed
      exceptions).
- [ ] **Result Integrity (`VR-###`)**: Recorded results match actual runs on
      the baseline commit/build hash with no silent skips, flaky retries hiding
      bugs, or undocumented workarounds.
- [ ] **Coverage Gap Honesty**: Every uncovered branch or line is resolved via
      a missing test, a missing `DER`/`LLR`, deleted dead code, or a documented
      defensive-code justification.

### E. Process Assurance Checklist (Pre-Release Check)
Distinct from technical review—verifies the team actually followed its own
project plan (`00-project-plan.md`) and technical guide (`05-technical-guide.md`):
- [ ] All planned milestone gates were completed (or deviations explicitly
      logged and approved in `00-project-plan.md`).
- [ ] Every merged branch had a socialized `RFC-###` and linked `TKT-###`.
- [ ] Required reviews (including independent reviews for `High-Criticality`)
      were recorded before closing tickets.
- [ ] All verification failures opened defect tickets (`TKT-###`) and ran
      regression verification after fixes; zero open blocking defects remain.
- [ ] `verify_traceability.py --root . --strict --require-verified` exits `0`.
- [ ] Product Configuration Manifest and Build/Verification Environment
      Manifest in `09-verification-report.md` match the tagged release build.

---

## 2. High-Reliability Coding & Architecture Best Practices

Apply core hygiene on every project, and tighten the high-criticality rules for
`High-Criticality` systems:

### Baseline (`Standard` & `High-Criticality`)
1. **Warnings Clean & Static Checks**: Enable strict compiler/linter/type-check
   flags and treat findings as errors in CI; run automated formatting and
   static analysis on every PR.
2. **Explicit Error Handling & Boundary Validation**: Validate inputs at every
   `ICD-###` boundary; check every error return; never silently ignore failures.
3. **Numeric & Units Discipline**: Document physical or domain units clearly
   (e.g., `_ms`, `_bytes`, `_usd_cents`, `_mrad_s`); guard against divide-by-
   zero, integer overflow, `NaN`/`Inf`, and lossy implicit casts.
4. **Small, Composable Functions**: Keep functions focused and low-complexity
   so reasoning, testing, and review stay straightforward.
5. **No Dead or Unexplained Code**: Every branch traces to a requirement or
   explicitly justified defensive guard; delete unused code paths rather than
   leaving them dormant.

### Additional Discipline for `High-Criticality` Components
6. **Simple, Predictable Control Flow**: Avoid recursion (direct or indirect)
   and complex jumps so call depth and stack usage stay statically analyzable.
7. **Bounded Loops & Resource Ceilings**: Give every loop a provable upper
   bound (except supervised top-level event/scheduler loops) and enforce clear
   memory/queue/concurrency ceilings (pre-allocating or bounding pools where
   latency determinism matters).
8. **Fault Isolation & Deterministic Timing**: Isolate critical components from
   untrusted or lower-criticality work (process/container/partition boundaries,
   timeouts, circuit breakers, watchdogs) and verify worst-case latency budgets
   with margin.

---

## 3. Configuration & Parameter Data Verification (`CFG-###` / `config/`)

External configuration files, lookup tables, calibration sets, routing rules,
and feature flags can break a system just as easily as source code. Treat any
parameter data that alters runtime behavior as a first-class verified artifact:

- **Specify (`CFG-###`)**: Define every parameter set in `07-detailed-design-spec.md`
  (or `04-architecture-and-icd.md`) with its schema, data types, units, valid
  min/max bounds, cross-field invariants, default/fallback behavior, and parent
  `Traces-To` requirement.
- **Version & Trace**: Store parameter files under version control (`config/`)
  with traceability links (`@trace CFG-###` in comments where supported, or via
  `rtm.csv` + checksummed manifest).
- **Validate Automatically**: Run schema, range, and integrity/checksum checks
  both at CI/build time and at load/startup time, rejecting invalid configs
  deterministically (verified by `UT-###`/`IT-###` invalid-config tests).
- **Change Control**: Modifying production parameter data requires an `RFC-###`,
  `TKT-###`, and targeted verification just like code changes.

---

## 4. Third-Party & Legacy Dependency Discipline

External libraries, SDKs, services, and legacy modules introduce hidden risks
if pulled in unchecked:

1. **Pin Exact Versions & Integrity Hashes**: Always commit lockfiles and
   cryptographic digests (containers, packages, submodules) so builds are
   reproducible and protected from silent upstream drift.
2. **Isolate Behind Explicit Interfaces (`ICD-###`)**: Wrap third-party or
   legacy dependencies behind a thin adapter boundary so the core domain logic
   depends only on your own `ICD-###` contract—making testing, fault injection,
   and replacement painless.
3. **Verify What You Actually Use**: Write integration tests (`IT-###`) against
   the real dependency (not just mocks) exercising the exact features, edge
   cases, error codes, and performance limits your requirements depend on.
4. **Audit Known Errata & Security Advisories**: Record known limitations,
   open CVEs/errata, license compatibility, and mitigation/upgrade plans in
   `03-derisk-and-hazard-plan.md` (`RSK-###`).
5. **Controlled Upgrades**: Treat dependency upgrades as tracked `TKT-###`
   changes with full regression verification of impacted `IT`/`ST`/`AT` cases.

---

## 5. Reproducible Build & Release Manifests

Record two distinct, immutable snapshots in `09-verification-report.md` for
every release so any build or test run can be audited or reproduced later:

1. **Product Configuration Manifest**: Exact release tag, git commit SHA,
   version/checksum of every built artifact (binary, container image digest,
   package tarball), shipped `config/` parameter files, and baselined V-Model
   documents (`rtm.csv`, specs, verification report).
2. **Build & Verification Environment Manifest**: Exact versions and digests of
   the compiler/runtime, build system, OS/architecture, dependency lockfile
   hash, static analyzers, and test/coverage tools used to produce and verify
   the release—plus confirmation that verification tools themselves were
   sanity-checked (e.g., golden/fault-injection smoke tests ensuring a failing
   check actually fails).

---

## 6. Configuration Management, Change Impact & Defect Control

- **Immutable Baselines**: Tag milestone baselines (`baseline-pdr-v1.0`,
  `baseline-cdr-v1.0`, `release-v1.0.0`) in Git.
- **Pre-Branch RFC**: Author and socialize `RFC-###` before opening a branch
  and committing changes.
- **Change Impact Analysis**: Before modifying a baselined requirement, design,
  config, or module, query `rtm.csv` to list all upstream/downstream impacted
  IDs and exact regression tests (`UT`/`IT`/`ST`/`AT`) that must re-run.
- **Formal Defect Tickets**: Any failure uncovered during formal verification
  opens a `TKT-###` (`DEFECT`) capturing reproduction steps, failing commit
  hash, root cause, fix trace, and re-verification `VR-###` before patching.
