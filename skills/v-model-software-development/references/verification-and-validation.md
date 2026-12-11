# Verification & Validation (V&V) Reference

This reference governs how software created under the V-Model is **verified**
(proven compliant with specifications at every layer) and **validated** (proven
fit for operational mission intent).

---

## 1. Verification vs. Validation

| Dimension | Verification | Validation |
| :--- | :--- | :--- |
| **Core Question** | *"Did we build the system right?"* | *"Did we build the right system?"* |
| **Reference Baseline** | `LLR`/`DES`, `ARCH`/`ICD`, `HLR`/`SSR` | `ConOps`, `SYS-REQ`, Operational Scenarios |
| **V-Model Phases** | Phase 9 (`UT`), Phase 10 (`IT`), Phase 11 (`ST`) | Phase 12 (`AT`) |
| **Primary Evidence** | Unit/Integration/System test reports, static analysis, coverage, reviews | Operational mission tests, HIL demonstrations, stakeholder acceptance |

---

## 2. The Four Formal Verification Methods

Assign one or more of the standard aerospace verification methods to every
`SYS-REQ`, `HLR`, `SSR`, and `LLR`:

1. **Test (`T`)**: Executing the software with controlled inputs (normal,
   boundary, and off-nominal/fault-injected) and comparing measured outputs
   against quantitative acceptance criteria. Preferred for all dynamic behavior.
2. **Analysis (`A`)**: Mathematical proof, WCET static timing analysis, stack
   depth bounding, formal methods (DO-333), FMEA/FTA, or numerical error
   propagation analysis where testing alone cannot exhaustively prove a bound.
3. **Inspection (`I`)**: Formal structured review of source code, design
   documents, configuration files, or build artifacts against explicit
   checklists (e.g., verifying coding standard compliance, static allocation,
   or traceability completeness).
4. **Demonstration (`D`)**: Observing functional operation under realistic
   end-to-end operational scenarios without intrusive instrumentation (common
   for HMI/operator workflows and mission sequences).

---

## 3. Requirements-Based Test Case Design (DO-178C Section 6.4.2)

Never design tests purely by reading the code ("coverage-chasing"). Derive
tests first from `LLR`, `ARCH`/`ICD`, `HLR`/`SSR`, and `SYS-REQ`, covering two
mandatory categories:

### A. Normal-Range Test Cases
- Nominal interior values for every input variable and mode.
- Equivalence class partitions covering all distinct functional branches.
- Exact boundary values (`min`, `min + ε`, `max - ε`, `max`).
- Every valid state transition in state machines (`DES-###`), including
  multi-step sequences and time-dependent transitions.

### B. Robustness (Off-Nominal & Fault-Injection) Test Cases
- Out-of-range inputs (`min - 1`, `max + 1`, negative values where unsigned/
  non-negative expected, zero divisors, `NaN`, `+/-Inf`, empty/oversized
  buffers, null pointers).
- Invalid state transition attempts (triggering out-of-sequence commands).
- Corrupted interface packets (bad CRC, truncated frames, stale sequence
  numbers, duplicate frames, dropped frames, reversed endianness).
- Timing and resource stress (burst arrival, missed deadline / watchdog
  timeout, sensor dropout, power-cycle/reset recovery).
- Hazard fault injection directly exercising every `HAZ-###` / `SSR-###` FDIR
  path.

---

## 4. Code & Structural Coverage Criteria

Measure coverage *after* writing requirements-based tests—not as a substitute
for them.

- **`Standard` Profile (default)**: Meet the line/branch coverage floor declared
  in `00-project-plan.md` (e.g., >= 85%–95%) alongside **100% requirements
  verification coverage** (every `LLR`, `ARCH`/`ICD`, `HLR`, and `SYS-REQ` has
  at least one passing `UT`/`IT`/`ST`/`AT` + `VR`).
- **`Aerospace Overlay` (opt-in — DO-178C reference thresholds)**: Only apply
  the formal table below when the project explicitly declares a DAL.

| DAL *(opt-in)* | Statement Coverage | Decision (Branch) Coverage | MC/DC | Data & Control Coupling |
| :--- | :--- | :--- | :--- | :--- |
| **DAL A** | 100% | 100% | **100%** | Required (verified at integration) |
| **DAL B** | 100% | **100%** | Recommended | Required |
| **DAL C** | **100%** | Recommended | Optional | Required |
| **DAL D–E** | Project floor (e.g. >= 80%) | Project floor | Optional | Recommended |

### Understanding MC/DC (DAL A)
Modified Condition/Decision Coverage requires that:
1. Every entry and exit point is invoked.
2. Every decision takes every possible outcome (`True` and `False`).
3. Every atomic condition within a decision takes every possible outcome.
4. **Each atomic condition is shown to independently affect the overall
   decision outcome** while all other conditions are held fixed.

### Mandatory Resolution for Any Uncovered Code (< 100%)
Whenever structural coverage reveals an uncovered line, branch, or condition,
classify it into exactly one of four buckets and take the required action:

1. **Inadequate Requirements-Based Tests** -> Add missing normal or robustness
   `UT-###`/`IT-###` test cases.
2. **Missing Requirement (Undocumented Behavior)** -> Add a derived `DER-###`
   / `LLR-###`, perform Safety Impact Assessment, and write tests for it.
3. **Extraneous / Dead Code** -> **Delete the code** (dead code is prohibited in
   safety-critical software).
4. **Justified Deactivated / Defensive Code** -> Document explicitly in
   `09-verification-report.md` with analysis proving it cannot inadvertently
   execute or cause unsafe behavior (e.g., unreachable hardware-fault guard
   tested via fault injection or verified by inspection/analysis).

---

## 5. Data Coupling & Control Coupling Verification

Required at Integration Verification (`IT-###`) for DAL A–C:

- **Data Coupling**: Verify that every shared variable, message buffer, or
  parameter passed between components (`ARCH-###` / `ICD-###`) is written by
  its intended producer, read by its intended consumer, uses matching units and
  types, and exhibits no unintended aliasing or race conditions.
- **Control Coupling**: Verify that every cross-component call, event, interrupt,
  or mode flag transitions control in the exact order and timing specified by
  `ARCH-###` and `DES-###`.

---

## 6. Test Execution Environments

Document which environment runs each verification level in
`08-verification-plan.md` (for typical software projects: local/CI unit &
integration suites, staging/containerized system test, and production-like
acceptance environment). When developing embedded or aerospace systems, map
levels across:

- **Host / SIL (Software-in-the-Loop)**: Fast deterministic execution of `UT-###`
  and logic-level `IT-###` on host with hardware abstractions/mocks.
- **PIL (Processor-in-the-Loop)**: Compiled with the target cross-compiler and
  run on target CPU or instruction-set simulator to verify codegen, endianness,
  floating-point behavior, stack usage, and WCET.
- **HIL (Hardware-in-the-Loop)**: Integrated target hardware connected to
  real-time plant/sensor simulators for formal `IT-###`, `ST-###`, and `AT-###`.

---

## 7. Review & Verification Independence

- **`Standard` Profile (default)**: Standard peer review of requirements,
  designs, code, and test results.
- **`High-Assurance` / `Aerospace Overlay` (opt-in, e.g., DAL A–B)**: The
  person (or agent pass) verifying an artifact did **not** author it:

- **Independent Requirements & Design Review**: Reviewer validates against
  parent specifications (`SYS-REQ` -> `HLR`, `HLR` -> `LLR`/`ARCH`) using a
  formal checklist.
- **Independent Test Authoring**: Verification engineer writes `UT`/`IT`/`ST`/
  `AT` cases strictly from `LLR`/`ICD`/`HLR`/`SYS-REQ` specifications without
  copying implementation assumptions.
- **Multi-Agent Independence Pattern**: When using AI coding agents, spawn a
  separate clean-context verifier/reviewer agent given only the specification
  documents and test harness to author/audit verification tests and perform
  independent code inspection.
