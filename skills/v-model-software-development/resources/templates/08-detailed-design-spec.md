# Detailed Design Specification & Low-Level Requirements (LLR / DES)

- **Document ID**: `SDD-LLR-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (CDR)`
- **Parent Baseline**: `04-architecture-and-icd.md` (`baseline-pdr-v1.0`)

---

## 1. Low-Level Requirements (`LLR-###`)

> Every `LLR-###` MUST be directly implementable and unit-testable (`UT-###`),
> and trace backward to `HLR`/`SSR` + `ARCH`/`ICD` (or `DER-###`).

### LLR-001: <Atomic Low-Level Requirement Title>

- **Traces-To**: HLR-001, ARCH-001, ICD-001
- **DAL** *(optional)*: `<N/A or A–E>`
- **Verification-Method**: Test
- **Status**: DRAFT
- **Statement**: `evaluate_mode_guard(ch_a, ch_b)` shall return `MODE_SAFE` whenever `abs(ch_a.rate_x - ch_b.rate_x) > 500` mrad/s for `>= 5` consecutive 10 ms cycles.
- **Boundary-Conditions**:
  - `diff == 500` mrad/s -> remains `NOMINAL` (threshold is strictly greater than)
  - `diff == 501` mrad/s for 4 cycles -> remains `NOMINAL`
  - `diff == 501` mrad/s for 5 cycles -> transitions to `SAFE`
  - Overflow / `NaN` / null input -> immediate `FAULT_INVALID_INPUT` -> `SAFE`
- **Acceptance-Criteria**: Verified via `UT-001` (normal, boundary, fault-injection) with 100% DAL-required coverage.

---

## 2. Detailed Design Units (`DES-###`)

### DES-001: <Module / Function / State Machine Design>

- **Traces-To**: ARCH-001, LLR-001
- **Target-Source-File**: `src/<module>/<file>.<ext>`
- **WCET-Budget**: `<= <X> us`
- **Stack-Budget**: `<= <Y> bytes`
- **Dynamic-Allocation**: `NONE (static state struct only)`

#### Data Structures & Invariants
```text
struct ModeGuardState {
    uint8_t consecutive_fault_cycles;  // range: 0..5, saturating
    Mode    current_mode;              // INIT | NOMINAL | DEGRADED | SAFE
    uint32_t latched_fault_mask;       // bitmask of active faults
};
```

#### State Transition Table / Algorithm
| Current State | Guard Condition | Next State | Output / Side Effect |
| :--- | :--- | :--- | :--- |
| `NOMINAL` | `input_invalid` | `SAFE` | Set `FAULT_INPUT_INVALID` |
| `NOMINAL` | `diff > 500` and `count + 1 < 5` | `NOMINAL` | `count++` |
| `NOMINAL` | `diff > 500` and `count + 1 >= 5` | `SAFE` | `count = 5`, set `FAULT_IMU_DIVERGE` |
| `NOMINAL` | `diff <= 500` | `NOMINAL` | `count = 0` |
| `SAFE` | Any flight input | `SAFE` | Latch persists until authorized ground reset |

---

## 3. Derived Detailed-Design Requirements (`DER-###`)

### DER-002: <Derived Low-Level Requirement>

- **Traces-To**: DES-001
- **Safety-Impact** *(optional; required with `--safety-critical`)*: SIA-NONE | HAZ-001
- **DAL** *(optional)*: `<N/A or A–E>`
- **Verification-Method**: Test | Analysis
- **Statement**: `<Exact requirement on internal counter saturation, endianness helper, etc.>`
- **Rationale**: `<Why required (and safety impact note if applicable)>`

---

## 4. CDR Sign-Off Checklist

- [ ] 100% of `HLR-###`, `ARCH-###`, and `ICD-###` (plus any `SSR-###`) decomposed into `LLR`/`DES`
- [ ] Every `LLR-###` has explicit normal + boundary + error criteria
- [ ] All `DER-###` documented with rationale *(and Safety Impact Assessments if applicable)*
- [ ] Design conforms to the engineering rules in `05-technical-guide.md` *(e.g., static allocation / no recursion if DAL A–C overlay is active)*
- [ ] `rtm.csv` updated with `LLR`/`DES` mappings
- [ ] Approved by: `<Name / Role / Date>`
