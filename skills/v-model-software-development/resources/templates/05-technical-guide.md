# Technical Guide & Engineering Standards

- **Document ID**: `GUIDE-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (CDR)`
- **Applies-To**: All engineers and AI agents contributing to `<project-name>`

---

## 1. Pinned Toolchain & Environment (`GUIDE-001`)

- **Traces-To**: ARCH-001

| Tool | Role | Exact Pinned Version | Qualification Level *(optional, DO-330)* |
| :--- | :--- | :--- | :--- |
| Compiler / Runtime | Build | `<e.g., Python 3.12.7 / rustc 1.82.0 / gcc 13.2.1>` | N/A |
| Build System | Reproducible Build | `<e.g., uv / Cargo / CMake 3.29.3>` | N/A |
| Static Analyzer | Lint & Checks | `<e.g., ruff + mypy / clippy / clang-tidy>` | N/A *(or TQL-5)* |
| Test & Coverage | V&V Execution | `<e.g., pytest + coverage.py / Unity + gcovr>` | N/A *(or TQL-5)* |
| Trace Auditor | RTM Audit | `verify_traceability.py` | N/A *(or TQL-5)* |

### Reproducible Setup Commands
```bash
# Exact commands to provision environment and verify tool versions
```

---

## 2. Coding Standard & Engineering Rules (`GUIDE-002`)

- **Traces-To**: ARCH-001
- **Base Standard**: `<Idiomatic language guide | MISRA C/C++ | NASA Power of 10 | Strict Rust | Typed Python>`
- **Project Rules**:
  1. Clean builds with warnings addressed (warnings-as-errors recommended).
  2. Explicit input validation, error handling, and overflow/`NaN`/`null` guards.
  3. Clear physical units on domain variables/types where applicable (e.g., `_ms`, `_mrad_s`, `_bytes`).
  4. Small, modular, easily unit-testable functions with zero unexplained dead code.
  5. *(Optional — Aerospace / DAL A–C overlay only)*: No recursion, statically bounded loops, and no dynamic heap allocation after initialization.

---

## 3. Traceability Annotation Convention (`GUIDE-003`)

- **Traces-To**: ARCH-001
- Every source file and critical function in `src/` MUST include:
  ```text
  @trace LLR-###, ARCH-###, DES-###
  ```
- Every test file and test case in `tests/` MUST include:
  ```text
  @trace UT-###, LLR-###   # or IT-###/ARCH-###, ST-###/HLR-###, AT-###/SYS-REQ-###
  ```
- Every commit MUST include trailers:
  ```text
  Ticket: TKT-###
  Traces-To: LLR-###, ARCH-###
  ```

---

## 4. Build, Verification & CI Commands (`GUIDE-004`)

- **Traces-To**: ARCH-001

```bash
# 1. Clean reproducible build
<build command>

# 2. Static analysis & formatting check
<lint / static-analysis command>

# 3. Unit tests + structural coverage (Statement / Decision / MC/DC)
<unit test & coverage command>

# 4. Integration, System & Acceptance tests (SIL / PIL / HIL)
<integration / system / acceptance test commands>

# 5. Bidirectional traceability audit
python3 <path-to-skill>/scripts/verify_traceability.py --root . --strict --require-verified
```

---

## 5. Runtime, Staging & Hardware Test Setup (`GUIDE-005`) *(as applicable)*

- **Traces-To**: ICD-001
- Document simulator setup, target flashing procedure, hardware-in-the-loop
  interlocks, calibration prerequisites, and artifact/log archiving paths.
