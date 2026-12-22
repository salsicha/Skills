# Verification & Validation (V&V) Reference

This reference governs how software is **verified** (proven compliant with
every specification layer) and **validated** (proven fit for real operational
use)—including requirements-based test design, reviewing the tests themselves,
built-artifact testing, configuration data verification, coverage gap
resolution, and reviewer independence.

---

## 1. Verification vs. Validation

| Dimension | Verification | Validation |
| :--- | :--- | :--- |
| **Core Question** | *"Did we build the system right?"* | *"Did we build the right system?"* |
| **Reference Baseline** | `LLR`/`DES`/`CFG`, `ARCH`/`ICD`, `HLR`/`SSR` | `ConOps`, `SYS-REQ`, Operational Scenarios |
| **V-Model Phases** | Phase 9 (`UT`), Phase 10 (`IT`), Phase 11 (`ST`) | Phase 12 (`AT`) |
| **Primary Evidence** | Unit/config/integration/system test reports, built-artifact runs, static checks, coverage, reviews | End-to-end operational tests, demos, stakeholder acceptance |

---

## 2. The Four Formal Verification Methods

Assign one or more verification methods to every `SYS-REQ`, `HLR`, `SSR`,
`LLR`, and `CFG`:

1. **Test (`T`)**: Execute the software (or built artifact) with controlled
   normal, boundary, and fault-injected inputs and assert outputs against exact
   acceptance criteria. Preferred for all dynamic behavior.
2. **Analysis (`A`)**: Mathematical proof, complexity/timing/memory bound
   analysis, concurrency/deadlock reasoning, or numerical error analysis where
   testing alone cannot exhaustively prove a bound.
3. **Inspection (`I`)**: Structured review of source code, design specs,
   configuration schemas, or release manifests against the checklists in
   [`engineering-and-review-standards.md`](./engineering-and-review-standards.md).
4. **Demonstration (`D`)**: Observe end-to-end functional operation under
   realistic operational workflows without intrusive test mocks.

---

## 3. Requirements-Based Test Case Design

Always derive tests from **specifications first** (`LLR`, `CFG`, `ARCH`/`ICD`,
`HLR`, `SYS-REQ`)—never purely by reading the implementation to chase coverage.
Cover both categories:

### A. Normal-Range Test Cases
- Representative interior values across every input equivalence partition.
- Exact boundary values (`min`, `min + ε`, `max - ε`, `max`).
- Every valid state transition in `DES-###`, including multi-step and
  time-dependent sequences.
- Valid `CFG-###` parameter sets across supported operating profiles.

### B. Robustness, Edge & Fault-Injection Test Cases
- Out-of-range and malformed inputs (`min - 1`, `max + 1`, negative values
  where non-negative expected, zero divisors, `NaN`, `+/-Inf`, empty/oversized
  payloads, `null`/`None`, invalid UTF-8/encoding).
- Invalid state-transition attempts and out-of-order commands.
- Corrupted interface messages (bad checksum/CRC, truncated frames, stale or
  duplicate sequence IDs, dropped packets, timeouts, partial writes).
- Invalid `CFG-###` config files (missing required keys, out-of-bounds values,
  bad checksums) verifying deterministic rejection or safe fallback.
- Resource/concurrency stress (burst load, backpressure, downstream outages,
  restart/recovery, fault injection on `HAZ-###` / `RSK-###` paths).

---

## 4. Reviewing the Tests & Test Results Themselves

Tests are code and can carry blind spots—especially when the same author or AI
agent writes both implementation and tests. Always apply the **Test &
Verification Results Review Checklist** in
[`engineering-and-review-standards.md`](./engineering-and-review-standards.md):

- Verify every test checks the *requirement's* acceptance criteria rather than
  tautologically echoing internal helper logic or over-mocking real behavior.
- Sanity-check test effectiveness (e.g., temporarily mutate a critical branch
  or inject a fault to verify the test actually fails).
- Audit recorded `VR-###` logs to confirm zero silent skips, hidden retries,
  weakened assertions, or stale build hashes.

---

## 5. Coverage Targets & The Four-Bucket Gap Resolution

Measure coverage *after* running requirements-based tests—not as a replacement
for them.

| Rigor Tier | Requirements Coverage | Code Coverage Guidance | Data & Control Flow |
| :--- | :--- | :--- | :--- |
| **`Standard`** | 100% of `LLR`/`CFG`/`ARCH`/`ICD`/`HLR`/`SYS-REQ` | Project floor in `00-project-plan.md` (recommended: >= 90% line & >= 85% branch) | Verified across `ICD-###` boundaries in `IT-###` |
| **`High-Criticality`** | 100% of all requirements & failure mitigations | 100% statement + 100% branch/decision (plus independent condition/MC/DC checks on critical decision logic) | Verified data & control coupling across all interacting modules |

### Resolving Any Uncovered Line or Branch
Classify every meaningful coverage gap into exactly one of four buckets:
1. **Missing Test Case** -> Add the missing normal, boundary, or robustness
   `UT-###`/`IT-###` test.
2. **Undocumented Behavior** -> Add a derived `DER-###` / `LLR-###` (with
   impact review) and test it.
3. **Dead / Unreachable Code** -> **Delete it.** Dead code adds risk and
   maintenance drag.
4. **Justified Defensive Guard** -> Keep it, tag it (`@trace`), and document in
   `09-verification-report.md` why it cannot be reached under normal execution
   and how it behaves if triggered.

---

## 6. Built-Artifact & Target-Environment Verification

Passing mocked unit tests on a developer laptop does not prove the shipped
artifact works. Ensure formal `IT-###`, `ST-###`, and `AT-###` verification
exercises the **actual built artifact** (compiled binary, container image,
packaged bundle, or target firmware) in a **target-representative environment**:

- **Host / Local**: Fast deterministic `UT-###` and logic-level `IT-###`.
- **Built-Artifact / Staging / Target-Representative**: Run `IT-###`, `ST-###`,
  and `AT-###` against the exact packaged release artifact with real configs
  (`config/`), real third-party dependencies/adapters, and representative
  OS/architecture/hardware constraints.
- **Host-vs-Target & Compiler Checks**: Document any environment differences
  (OS, CPU arch, endianness, optimization flags, runtime versions) in
  `09-verification-report.md`, and for `High-Criticality` compiled code, inspect
  compiler optimization or generated code behavior on critical branches.

---

## 7. Review & Verification Independence

- **`Standard` Tier**: Structured peer review of requirements, RFCs, designs,
  code, tests, and verification results using the checklists in
  [`engineering-and-review-standards.md`](./engineering-and-review-standards.md).
- **`High-Criticality` Tier**: Separate authorship from verification — the
  reviewer or verifier (or a separate clean-context AI agent pass operating
  strictly from specifications and test logs) should not be the author of the
  code under review.
