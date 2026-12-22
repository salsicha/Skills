# Technical Guide & Engineering Standards

- **Document ID**: `GUIDE-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (CDR)`
- **Applies-To**: All engineers and AI agents contributing to `<project-name>`

---

## 1. Pinned Toolchain & Build Environment Manifest (`GUIDE-001`)

- **Traces-To**: ARCH-001

| Tool / Component | Role | Exact Pinned Version / Digest | Verification / Sanity Check |
| :--- | :--- | :--- | :--- |
| OS / Base Image | Build & Test Host | `<e.g., macOS 15.x / debian:bookworm-slim@sha256:...>` | Pinned digest |
| Compiler / Runtime | Build | `<e.g., Python 3.12.7 / rustc 1.82.0 / gcc 13.2.1>` | Version check in CI |
| Build / Package Tool | Reproducible Build | `<e.g., uv 0.5.x / Cargo / CMake 3.29.3>` | Lockfile committed |
| Static Analyzer | Lint & Type Checks | `<e.g., ruff + mypy / clippy / clang-tidy>` | Golden negative check |
| Test & Coverage | V&V Execution | `<e.g., pytest + coverage.py / cargo test>` | Fault-injection smoke check |
| Trace Auditor | RTM Audit | `verify_traceability.py` | Verified on test fixtures |

### Reproducible Setup Commands
```bash
# Exact commands to provision environment, verify tool versions, and install locked deps
```

---

## 2. Coding Standard & Engineering Rules (`GUIDE-002`)

- **Traces-To**: ARCH-001
- **Base Standard**: `<Idiomatic project style / strict static profile>`
- **Project Rules**:
  1. Clean builds with warnings treated as errors (`-Werror` / strict lint & type checks).
  2. Explicit input validation at every `ICD-###` boundary, explicit error handling, and overflow/`NaN`/`null` guards.
  3. Explicit units on domain variables/types where applicable (e.g., `_ms`, `_bytes`, `_usd_cents`).
  4. Small, composable, reviewable functions with zero dead or unexplained code.
  5. *(High-Criticality tier)*: Avoid recursion, bound all loops and resource pools, and enforce deterministic timeouts/isolation.

---

## 3. Traceability & Configuration Data Convention (`GUIDE-003`)

- **Traces-To**: ARCH-001
- Every source file in `src/` MUST include `@trace LLR-###, ARCH-###, DES-###` (or `@trace-exempt <reason>` for non-behavioral boilerplate).
- Every test file in `tests/` MUST include `@trace UT-###, LLR-###` (or `IT`/`ST`/`AT` counterparts).
- Every parameter/config file in `config/` MUST be traced to `CFG-###` (via `# @trace CFG-###` or `rtm.csv` + checksum) and validated against its schema in CI and on load.
- Every branch requires a socialized `RFC-###` before creation; every commit includes:
  ```text
  RFC: RFC-###
  Ticket: TKT-###
  Traces-To: LLR-###, ARCH-###
  ```

---

## 4. Build, Verification & CI Commands (`GUIDE-004`)

- **Traces-To**: ARCH-001

```bash
# 1. Clean reproducible build
<build command>

# 2. Static analysis, lint, formatting & config schema validation
<lint / static-analysis / config-check command>

# 3. Unit & config tests + coverage
<unit test & coverage command>

# 4. Integration, System & Acceptance tests against the built artifact
<built-artifact test commands>

# 5. Bidirectional traceability audit
python3 <path-to-skill>/scripts/verify_traceability.py --root . --strict --require-verified
```

---

## 5. Target-Representative Execution & Artifact Packaging (`GUIDE-005`)

- **Traces-To**: ICD-001
- Document how to build the release artifact (binary, container image, package),
  stand up the target-representative test environment, verify real dependencies
  and `config/` files, and capture checksums for the release manifests.
