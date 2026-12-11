# Technical Guide & Engineering Standards

- **Document ID**: `GUIDE-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (CDR)`
- **Applies-To**: All engineers and AI agents contributing to `<project-name>`

---

## 1. Pinned Toolchain & Environment (`GUIDE-001`)

- **Traces-To**: ARCH-001

| Tool | Role | Exact Pinned Version | Qualification Level (DO-330) |
| :--- | :--- | :--- | :--- |
| Compiler / Runtime | Build | `<e.g., gcc-arm-none-eabi 13.2.1 / rustc 1.82.0>` | N/A (verified output) |
| Build System | Reproducible Build | `<e.g., CMake 3.29.3 + Ninja 1.12.1 / Cargo>` | N/A |
| Static Analyzer | Safety & Lint | `<e.g., clang-tidy + cppcheck / clippy / ruff+mypy>` | TQL-5 (if credit taken) |
| Test & Coverage | V&V Execution | `<e.g., Unity + gcovr / pytest + coverage.py>` | TQL-5 |
| Trace Auditor | RTM Audit | `verify_traceability.py` | TQL-5 |

### Reproducible Setup Commands
```bash
# Exact commands to provision environment and verify tool versions
```

---

## 2. Coding Standard & Safety-Critical Rules (`GUIDE-002`)

- **Traces-To**: SSR-001, ARCH-001
- **Base Standard**: `<MISRA C:2023 / MISRA C++:2023 / NASA Power of 10 / Strict Rust / Typed Python>`
- **Mandatory Rules**:
  1. Zero compiler warnings (`-Wall -Wextra -Werror -Wconversion` or equivalent).
  2. No recursion (direct or indirect); all loops statically bounded.
  3. No dynamic heap allocation after `INIT` phase (for DAL A–C).
  4. Explicit bounds checks, null/error handling, and `NaN`/`Inf`/overflow guards.
  5. Functions kept concise (`<= 60 LOC`, cyclomatic complexity `<= 10`) to ensure MC/DC clarity.
  6. Physical units suffixed on variables/types (e.g., `_ms`, `_mrad_s`, `_pa`).
  7. Zero dead/unreachable code; defensive guards tagged with `@trace SSR-###`.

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

## 5. SIL / PIL / HIL Execution & Hardware Safety Precautions (`GUIDE-005`)

- **Traces-To**: ICD-001
- Document simulator setup, target flashing procedure, hardware-in-the-loop
  interlocks, calibration prerequisites, and artifact/log archiving paths.
