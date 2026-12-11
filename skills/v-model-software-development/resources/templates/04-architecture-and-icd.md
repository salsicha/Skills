# Software Architecture Design & Interface Control Document (ICD)

- **Document ID**: `ARCH-ICD-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (PDR)`
- **Parent Baseline**: `02-software-requirements-spec.md`

---

## 1. Architectural Overview & Partitioning Strategy

Insert a clear Mermaid diagram or ASCII block diagram showing components
(`ARCH-###`), partitions (time/space isolation), data flows, and external
interfaces (`ICD-###`).

```mermaid
flowchart LR
    EXT["External Sensors (ICD-001)"] --> INGEST["ARCH-001: Input & Validation"]
    INGEST --> CORE["ARCH-002: Control & Mode Logic"]
    INGEST --> FDIR["ARCH-003: FDIR Monitor"]
    FDIR --> CORE
    CORE --> OUT["External Actuators / Telemetry (ICD-002)"]
```

- **Time Partitioning / Scheduling**: `<e.g., Fixed-priority rate-monotonic / cyclic executive, 100 Hz minor frame>`
- **Space Partitioning / Memory Model**: `<Static allocation only; MPU/MMU regions or process boundaries>`
- **FDIR Strategy**: `<Watchdogs, dual-channel voting, range/rate checks, deterministic safe-state latch>`

---

## 2. Software Components (`ARCH-###`)

### ARCH-001: <Component Name>

- **Traces-To**: HLR-001
- **DAL** *(optional)*: `<N/A or A–E>`
- **Partition / Execution Context**: `<Task/Core, Period, Priority>`
- **Budgets**: `WCET <= <X> ms`, `RAM <= <Y> KiB`, `Stack <= <Z> KiB`
- **Responsibilities**: `<Cohesive single-responsibility summary>`
- **Dependencies**: `<Upstream/downstream ARCH-### and ICD-###>`
- **Source-Mapping**: `src/<component>/`

---

## 3. Interface Control Definitions (`ICD-###`)

### ICD-001: <Interface Name>

- **Traces-To**: SYS-REQ-001, HLR-001, ARCH-001
- **Direction**: Input | Output | Bidirectional
- **Transport / Protocol**: `<CAN / MIL-STD-1553 / ARINC 429 / SpaceWire / SPI / UART / gRPC / IPC>`
- **Rate & Latency**: `<e.g., 100 Hz, max age <= 20 ms>`
- **Byte Order & Framing**: `<Big-endian / Little-endian, sync header, CRC-32>`
- **Timeout / Fault Handling**: `<Behavior after N missed frames or bad CRC>`

| Field | Offset | Type | Units | Valid Range | Scaling / Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `seq_num` | `0` | `uint32` | count | `0..2^32-1` | Monotonic wraparound |
| `rate_x` | `4` | `int32` | `mrad/s` | `-5000..5000` | Signed fixed-point |
| `crc32` | `8` | `uint32` | — | IEEE 802.3 | Covers bytes `0..7` |

---

## 4. Architecture Decision Records (`ADR-###`)

### ADR-001: <Architectural Decision Title>

- **Traces-To**: HLR-001, RSK-001, SPIKE-001
- **Status**: ACCEPTED | SUPERSEDED
- **Context**: `<Constraints and technical problem>`
- **Decision**: `<Chosen architectural approach>`
- **Alternatives Considered**: `<Option A, Option B and why rejected>`
- **Safety & Verification Implications**: `<Impact on DAL, WCET, partitioning, testing>`

---

## 5. Derived Architectural Requirements (`DER-###`)

> Every requirement introduced by the architecture that does not directly trace
> to an `HLR`/`SYS-REQ` MUST be listed here with rationale. Add `Safety-Impact`
> when using the `High-Assurance` or `Aerospace Overlay` profile.

### DER-001: <Derived Requirement Title>

- **Traces-To**: ARCH-001, ADR-001
- **Safety-Impact** *(optional; required with `--safety-critical`)*: SIA-NONE | HAZ-001
- **DAL** *(optional)*: `<N/A or A–E>`
- **Verification-Method**: Test | Analysis | Inspection
- **Statement**: The software shall `<derived architectural constraint>`.
- **Rationale**: `<Why this derived constraint is needed (and safety analysis if applicable)>`.

---

## 6. PDR Sign-Off Checklist

- [ ] 100% of `HLR-###` and `SSR-###` allocated to `ARCH-###`/`ICD-###`
- [ ] All critical `RSK-###` technical risks retired via `SPIKE-###` or mitigated
- [ ] All `DER-###` documented with rationale *(and Safety Impact Assessments if applicable)*
- [ ] WCET, RAM, and stack budgets fit within hardware envelope with margin
- [ ] Approved by: `<Name / Role / Date>`
