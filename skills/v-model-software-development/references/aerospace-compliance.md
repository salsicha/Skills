# Aerospace & Safety-Critical Compatibility Overlay (Optional)

> **Optional Reference — Not Enforced by Default**: Do **not** impose the
> regulatory requirements in this file on `Standard` V-Model projects. Use this
> crosswalk and overlay only when a user explicitly asks to align a project
> with aerospace or safety-critical software assurance standards, or needs to
> map existing skill artifacts into a certification/mission-assurance package.

---

## 1. Applicable Standards Crosswalk

| Domain / Authority | Primary Standard | Complementary Standards |
| :--- | :--- | :--- |
| **Civil Aviation** | RTCA DO-178C / EUROCAE ED-12C | ARP4754A/B (System Dev), ARP4761 (Safety Assessment), DO-330 (Tool Qualification), DO-331 (Model-Based), DO-332 (OO), DO-333 (Formal Methods) |
| **NASA Spaceflight** | NPR 7150.2D (NASA Software Engineering Requirements) | NASA-STD-8739.8 (SW Assurance), NASA-STD-8719.13 (SW Safety), JPL Power of 10 |
| **European Space (ESA)** | ECSS-E-ST-40C (Space Software Engineering) | ECSS-Q-ST-80C (SW Product Assurance) |
| **Defense / Avionics** | MIL-STD-498 / IEEE 12207 / DO-178C | JSF AV C++ Coding Standard, MISRA C:2023 / C++:2023, ARINC 653 |

---

## 2. Design Assurance Level (DAL) & Criticality Tailoring Matrix

When opting into the Aerospace Overlay, assign each software component a Design
Assurance Level (or equivalent NASA Class / ECSS Category) during Phase 0 based
on the system-level Functional Hazard Assessment (FHA).

| Level | Failure Condition | NASA Class | ECSS Cat | Verification Independence | Structural Coverage Required | CM Control Category |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **DAL A** | Catastrophic (loss of vehicle/life) | Class A | Cat A | Full independence on reviews, test authoring, test execution, and coverage analysis | **MC/DC** + Decision + Statement + Data & Control Coupling + Object Code / Source-to-Object traceability | CC1 (Strict) |
| **DAL B** | Hazardous / Severe-Major | Class B | Cat B | Independence on reviews, verification of HLRs/LLRs, and structural coverage | **Decision (Branch)** + Statement + Data & Control Coupling | CC1 (Strict) |
| **DAL C** | Major | Class C | Cat C | Peer review required; independence recommended for safety requirements | **Statement** + Data & Control Coupling | CC1 / CC2 |
| **DAL D** | Minor | Class D | Cat D | Peer review required | Requirements-based HLR verification (unit/structural optional unless specified) | CC2 |
| **DAL E** | No Safety Effect | Class E | N/A | Standard engineering review | Team baseline coverage | CC2 |

> **Mixed-Criticality Rule**: When software of different DALs coexists on the
> same processor, either elevate all software to the highest DAL present OR
> enforce verified **Time and Space Partitioning** (e.g., ARINC 653, MMU/MPU
> isolation, static CPU time budgets) proven through `ARCH`/`ICD` and
> integration verification (`IT-###`).

---

## 3. Mapping Skill Artifacts to DO-178C / NPR 7150.2 Life Cycle Data

| Skill Artifact | DO-178C Equivalent | NASA NPR 7150.2 Equivalent |
| :--- | :--- | :--- |
| `00-project-plan.md` | PSAC, SDP, SCMP, SQAP | Software Management Plan (SMP), SCM Plan |
| `01-conops-and-system-reqs.md` | System Requirements Allocated to SW | ConOps & System Requirements |
| `02-software-requirements-spec.md` | Software Requirements Data (SRD / HLR) | Software Requirements Specification (SRS) |
| `03-derisk-and-hazard-plan.md` | Safety Assessment Inputs & Risk Plan | Software Safety & Risk Management Plan |
| `04-architecture-and-icd.md` | Software Design Description (Architecture) | Architectural Design & ICD |
| `05-technical-guide.md` | Software Coding & Design Standards | SW Coding Standards & Build/Dev Guide |
| `06-timeline-and-milestones.md` | Schedule & Certification Milestones | Master Schedule & Milestone Plan |
| `07-detailed-design-spec.md` | Software Design Description (LLR/Detail) | Detailed Design Document (SDD) |
| `08-verification-plan.md` | SVP, SVCP (Verification Cases & Procedures) | Software Test Plan & Test Procedures |
| `09-verification-report.md` | SVR (Verification Results) & SAS | Software Test Report & Assurance Summary |
| `rtm.csv` | Bidirectional Trace Data | Bidirectional Traceability Matrix |
| `tickets/TKT-*.md` | Problem Reports (PRs) & Change Requests | Software Change Requests & Discrepancy Reports |

---

## 4. Safety-Critical Coding & Architecture Rules (Baseline for `05-technical-guide.md`)

When applying the Aerospace Overlay at **DAL A–C**, consider enabling the
following baseline rules—derived from NASA/JPL's *Power of 10*, MISRA C/C++,
and DO-178C deterministic execution principles—in `05-technical-guide.md`. For
non-safety-critical `Standard` projects, use idiomatic language conventions
instead.

1. **Simple Control Flow**: No `goto`, no `setjmp`/`longjmp`, and **no direct
   or indirect recursion** (ensures statically analyzable call graph and bounded
   stack depth).
2. **Statically Bounded Loops**: Every loop must have a provable, fixed upper
   bound (except the top-level cyclic scheduler/executive loop, which must be
   explicitly annotated and guarded by a watchdog).
3. **No Dynamic Heap Allocation After Initialization**: All memory buffers,
   queues, and pools must be statically allocated or initialized once during
   boot/startup (`INIT` mode). Eliminates fragmentation, OOM crashes, and
   non-deterministic allocator latency.
4. **Deterministic Timing & WCET**: Every periodic task and interrupt handler
   must have a documented Worst-Case Execution Time (WCET) budget verified via
   static analysis and/or target measurement with margin (typically >= 20–30%).
5. **Explicit Error Handling & Return Checking**: Every non-void function return
   value and every input parameter boundary must be checked at module
   boundaries (defensive programming paired with documented fault behavior).
6. **Bounded Function Size & Complexity**: Keep functions small and reviewable
   (e.g., <= 60 LOC, cyclomatic complexity <= 10–15) to make MC/DC analysis and
   independent inspection tractable.
7. **Zero Compiler Warnings & Strict Static Analysis**: Compile with maximum
   warnings treated as errors (`-Wall -Wextra -Werror -Wconversion` or language
   equivalent) and run at least two independent static analysis / linting
   checks with zero unwaived findings.
8. **Numeric & Units Discipline**: Explicitly document physical units (SI
   preferred) and coordinate frames in `ICD-###` and `DES-###`. Guard against
   integer overflow, divide-by-zero, `NaN`/`Inf` propagation, and unsafe
   implicit casts.
9. **No Dead, Unreachable, or Undocumented Deactivated Code**: Every branch
   must trace to an `LLR`/`DER`/`SSR`. If deactivated code exists (e.g.,
   hardware-specific config branches), verify via analysis/test that it cannot
   inadvertently execute in the target configuration (DO-178C 6.4.4.3.d).

---

## 5. Configuration Management (CM) & Problem Reporting

- **Baseline Control (CC1)**: Every requirement document, design document,
  source file, build script, test case, test result, and `rtm.csv` must live
  under version control (Git) with immutable release tags (e.g.,
  `baseline-pdr-v1.0`, `baseline-cdr-v1.0`, `release-v1.0.0`) and cryptographic
  hashes recorded in `09-verification-report.md`.
- **Change Impact Analysis**: Any post-baseline change to a requirement,
  architecture, or source file requires a `TKT-###` Change Request detailing:
  1. Upstream/downstream affected IDs (queried via `rtm.csv`).
  2. Safety Impact Assessment (does this alter any `HAZ-###` or `SSR-###`?).
  3. Regression verification scope (which `UT`/`IT`/`ST`/`AT` must re-run).
- **Problem Reports (PRs)**: Any test failure or anomaly during formal
  verification (`TRR` onward) MUST open a `TKT-###` of type `DEFECT/PR` before
  code changes are made, capturing reproduction steps, affected baseline hash,
  root cause, fix trace, and re-verification `VR-###` ID.

---

## 6. Tool Qualification Awareness (DO-330, Opt-In)

Under the Aerospace Overlay, record each compiler, static analyzer, code
generator, test harness, and coverage tool in `05-technical-guide.md` with its
exact pinned version and whether qualification credit is claimed:

- **Development Tools (TQL-1 to TQL-4)**: Tools whose output is part of the
  airborne/flight software and not independently verified (e.g., auto-code
  generators). Requires formal qualification or full independent verification
  of generated output.
- **Verification Tools (TQL-5)**: Tools used to reduce, eliminate, or automate
  verification processes (e.g., test runners, coverage analyzers,
  `verify_traceability.py`). Pin exact versions and verify tool output against
  known-good test fixtures (e.g., intentional fault injection / golden tests).
