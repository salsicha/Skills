# Software Architecture Design, ICDs & Dependency Isolation

- **Document ID**: `ARCH-ICD-001`
- **Version**: `0.1.0`
- **Status**: `DRAFT` | `BASELINED (PDR)`
- **Parent Baseline**: `02-software-requirements-spec.md`

---

## 1. Architectural Overview & Isolation Strategy

Insert a clear Mermaid or ASCII diagram showing components (`ARCH-###`),
external/internal interfaces (`ICD-###`), configuration inputs (`CFG-###`), and
third-party dependency wrappers.

```mermaid
flowchart LR
    EXT["External Clients / Inputs (ICD-001)"] --> INGEST["ARCH-001: Input & Validation"]
    CFG["Config Data (CFG-001)"] --> CORE["ARCH-002: Core Logic"]
    INGEST --> CORE
    CORE --> WRAP["ARCH-003: Third-Party Adapter (ICD-002)"]
```

- **Execution / Concurrency Model**: `<Async / worker pool / fixed-priority loop, timeouts, backpressure>`
- **Isolation & Memory Model**: `<Process/module boundaries, resource ceilings, bounded queues>`
- **Fault Handling & Recovery**: `<Validation, retries with deadlines, circuit breakers, safe fallback>`

---

## 2. Software Components (`ARCH-###`)

### ARCH-001: <Component Name>

- **Traces-To**: HLR-001
- **Execution Context**: `<Service / Module / Worker, concurrency model>`
- **Budgets**: `Latency <= <X> ms`, `Memory <= <Y> MiB`
- **Responsibilities**: `<Cohesive single-responsibility summary>`
- **Dependencies**: `<Upstream/downstream ARCH-###, ICD-###, CFG-###>`
- **Source-Mapping**: `src/<component>/`

---

## 3. Interface Control Definitions (`ICD-###`)

### ICD-001: <Interface Name>

- **Traces-To**: SYS-REQ-001, HLR-001, ARCH-001
- **Direction**: Input | Output | Bidirectional
- **Transport / Protocol**: `<HTTP/JSON / gRPC / Queue / IPC / Binary / Serial>`
- **Rate & Latency**: `<e.g., max 500 ms deadline, idempotency rules>`
- **Encoding & Integrity**: `<UTF-8 / Protobuf / byte order, schema version, checksum>`
- **Timeout / Error Contract**: `<Exact error codes and behavior on timeout or malformed input>`

| Field | Type | Units | Valid Range | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `request_id` | `string` | — | UUIDv4 | Idempotency key |
| `deadline_ms` | `uint32` | `ms` | `1..30000` | Relative timeout |

---

## 4. Third-Party & Legacy Dependency Register

Pin every external library, SDK, or legacy component, isolate it behind an
explicit `ICD-###` wrapper, and record verification scope and known errata.

| Dependency | Exact Pinned Version / Digest | Wrapper `ICD-###` | Verified Behaviors (`IT-###`) | Known Errata / Advisories (`RSK-###`) |
| :--- | :--- | :--- | :--- | :--- |
| `<library/service>` | `<exact version + lock hash>` | `ICD-002` | `IT-002` | `<none or RSK-002>` |

---

## 5. Architecture Decision Records (`ADR-###`)

### ADR-001: <Architectural Decision Title>

- **Traces-To**: HLR-001, RSK-001, SPIKE-001
- **Status**: ACCEPTED | SUPERSEDED
- **Context**: `<Constraints and technical problem>`
- **Decision**: `<Chosen architectural approach>`
- **Alternatives Considered**: `<Option A, Option B and why rejected>`
- **Trade-Offs & Verification Implications**: `<Impact on reliability, latency, testing>`

---

## 6. Derived Architectural Requirements (`DER-###`)

> Every constraint introduced by the architecture that does not directly trace
> to an `HLR`/`SYS-REQ` MUST be listed here with explicit rationale and impact
> review.

### DER-001: <Derived Requirement Title>

- **Traces-To**: ARCH-001, ADR-001
- **Impact**: `<None / Affects latency, security, or HAZ-###>`
- **Verification-Method**: Test | Analysis | Inspection
- **Statement**: The software shall `<derived architectural constraint>`.
- **Rationale**: `<Why required and confirmation it introduces no unmitigated failure mode>`.

---

## 7. PDR Sign-Off Checklist

- [ ] Architecture & Design Review Checklist passed (`engineering-and-review-standards.md`)
- [ ] 100% of `HLR-###` (and any `SSR-###`) allocated to `ARCH-###`/`ICD-###`
- [ ] Third-party/legacy dependencies pinned and wrapped behind `ICD-###`
- [ ] All critical `RSK-###` technical risks retired via `SPIKE-###` or mitigated
- [ ] All `DER-###` documented with rationale and impact review
- [ ] Approved by: `<Name / Role / Date>`
