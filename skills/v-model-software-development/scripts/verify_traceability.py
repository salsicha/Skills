#!/usr/bin/env python3
"""Bidirectional V-Model Requirements Traceability Auditor.

Zero-dependency Python 3 utility for validating end-to-end V-Model traceability
across requirements, risks, optional critical failure modes, architecture,
ICDs, detailed design, configuration specs (CFG), RFCs, tickets, production
source code, configuration data files, tests, verification results, and the
master Requirements Traceability Matrix (rtm.csv).

Exit codes:
  0 - Audit passed (0 errors; and 0 warnings when --strict is set)
  1 - Audit failed (traceability gaps, dangling IDs, orphans, or unverified items)
  2 - Usage / configuration error
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

CANONICAL_PREFIXES = (
    "SYS-REQ",
    "HLR",
    "SSR",
    "HAZ",
    "RSK",
    "SPIKE",
    "ARCH",
    "ICD",
    "ADR",
    "GUIDE",
    "MS",
    "TKT",
    "RFC",
    "LLR",
    "DES",
    "CFG",
    "DER",
    "UT",
    "IT",
    "ST",
    "AT",
    "VR",
)

PREFIX_ALTERNATION = "|".join(sorted(CANONICAL_PREFIXES, key=len, reverse=True))
ID_RE = re.compile(rf"\b({PREFIX_ALTERNATION})-(\d+)\b")
HEADING_ID_RE = re.compile(
    rf"^(#{{1,6}})\s+`?(({PREFIX_ALTERNATION})-\d+)`?(?:\s*[:—\-].*|\s*)$"
)
META_BULLET_RE = re.compile(r"^\s*-\s+\*\*([A-Za-z0-9_\-/ ]+)\*\*\s*:\s*(.+?)\s*$")
META_PLAIN_RE = re.compile(r"^\s*-\s+([A-Za-z][A-Za-z0-9_\-/ ]{1,30})\s*:\s*(.+?)\s*$")
TRACE_TAG_RE = re.compile(r"@trace\b([^\n\r*]*)")
JSON_TRACE_RE = re.compile(r'"_trace"\s*:\s*(\[[^\]]*\]|"[^"]*")')
TRACE_EXEMPT_RE = re.compile(r"@trace-exempt\b")
SPIKE_REF_RE = re.compile(
    r"(?:^|[\s\"'(/<])spikes/|(?:\b(?:from|import|use)\s+spikes(?:\b|\.|::))"
)

SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
    "target",
    "build",
    "dist",
    "venv",
    ".venv",
}

BINARY_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".ico",
    ".pdf",
    ".zip",
    ".tar",
    ".gz",
    ".bz2",
    ".xz",
    ".so",
    ".dylib",
    ".dll",
    ".exe",
    ".o",
    ".a",
    ".bin",
    ".elf",
    ".hex",
    ".wasm",
    ".pyc",
}


@dataclass
class Artifact:
    artifact_id: str
    prefix: str
    file_path: str
    line_number: int
    title: str
    metadata: Dict[str, str] = field(default_factory=dict)
    traces_to: Set[str] = field(default_factory=set)
    verifies: Set[str] = field(default_factory=set)
    mitigates: Set[str] = field(default_factory=set)
    mitigated_by: Set[str] = field(default_factory=set)
    depends_on: Set[str] = field(default_factory=set)
    milestone: Set[str] = field(default_factory=set)
    safety_impact_raw: str = ""
    safety_impact_ids: Set[str] = field(default_factory=set)
    result: str = ""
    status: str = ""
    allocated_to: str = ""


@dataclass
class Finding:
    severity: str  # ERROR | WARNING
    rule: str
    artifact: str
    message: str


def extract_ids(text: str) -> Set[str]:
    return {f"{m.group(1)}-{m.group(2)}" for m in ID_RE.finditer(text)}


def id_prefix(artifact_id: str) -> str:
    m = ID_RE.fullmatch(artifact_id)
    return m.group(1) if m else ""


def parse_markdown_file(path: Path, root: Path, findings: List[Finding]) -> List[Artifact]:
    artifacts: List[Artifact] = []
    rel_path = str(path.relative_to(root))
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        findings.append(
            Finding("WARNING", "PARSE", rel_path, "Could not decode markdown file as UTF-8")
        )
        return artifacts

    current: Optional[Artifact] = None
    current_heading_level = 0

    for lineno, line in enumerate(lines, start=1):
        heading_match = HEADING_ID_RE.match(line.strip())
        if heading_match:
            level = len(heading_match.group(1))
            art_id = heading_match.group(2)
            prefix = heading_match.group(3)
            current = Artifact(
                artifact_id=art_id,
                prefix=prefix,
                file_path=rel_path,
                line_number=lineno,
                title=line.strip().lstrip("#").strip(),
            )
            current_heading_level = level
            artifacts.append(current)
            continue

        # A heading of equal or higher level without an artifact ID closes current block
        if line.startswith("#"):
            hashes = len(line) - len(line.lstrip("#"))
            if hashes <= current_heading_level:
                current = None
                current_heading_level = 0
            continue

        if current is None:
            continue

        m = META_BULLET_RE.match(line) or META_PLAIN_RE.match(line)
        if not m:
            continue

        raw_key = m.group(1).strip().lower().replace(" ", "-")
        raw_val = m.group(2).strip()
        current.metadata[raw_key] = raw_val
        ids = extract_ids(raw_val)

        if raw_key in ("traces-to", "trace-to", "parent", "parents"):
            current.traces_to.update(ids)
        elif raw_key in ("verifies", "verified-by"):
            if raw_key == "verifies":
                current.verifies.update(ids)
        elif raw_key == "mitigates":
            current.mitigates.update(ids)
        elif raw_key == "mitigated-by":
            current.mitigated_by.update(ids)
        elif raw_key in ("depends-on", "blocked-by"):
            current.depends_on.update(ids)
        elif raw_key == "milestone":
            current.milestone.update(ids)
        elif raw_key in ("safety-impact", "sia"):
            current.safety_impact_raw = raw_val
            current.safety_impact_ids.update(ids)
        elif raw_key == "result":
            current.result = raw_val.strip("` ").upper()
        elif raw_key == "status":
            current.status = raw_val.strip("` ").upper()
        elif raw_key == "allocated-to":
            current.allocated_to = raw_val.strip("` ").upper()

    return artifacts


def iter_code_files(directory: Path) -> Iterable[Path]:
    if not directory.exists():
        return
    for dirpath, dirnames, filenames in os.walk(directory):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            if fpath.suffix.lower() in BINARY_EXTENSIONS:
                continue
            if fname in (".DS_Store", "__init__.py", "conftest.py"):
                continue
            yield fpath


def scan_code_directory(
    directory: Path,
    root: Path,
    kind: str,
    findings: List[Finding],
) -> Tuple[Dict[str, Set[str]], Set[str]]:
    """Return (file_rel -> traced IDs, exempt_files)."""
    file_traces: Dict[str, Set[str]] = {}
    exempt_files: Set[str] = set()

    for fpath in iter_code_files(directory):
        rel_path = str(fpath.relative_to(root))
        try:
            text = fpath.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        if TRACE_EXEMPT_RE.search(text):
            exempt_files.add(rel_path)

        found_ids: Set[str] = set()
        for match in TRACE_TAG_RE.finditer(text):
            found_ids.update(extract_ids(match.group(1)))

        file_traces[rel_path] = found_ids

        if kind == "src" and SPIKE_REF_RE.search(text):
            findings.append(
                Finding(
                    "ERROR",
                    "SPIKE_QUARANTINE",
                    rel_path,
                    "Production source file references quarantined 'spikes/' path",
                )
            )

        if not found_ids and rel_path not in exempt_files:
            rule = "UNTRACED_SOURCE" if kind == "src" else "UNTRACED_TEST"
            findings.append(
                Finding(
                    "ERROR",
                    rule,
                    rel_path,
                    f"{'Production source' if kind == 'src' else 'Test'} file has no @trace annotation (and is not @trace-exempt)",
                )
            )

    return file_traces, exempt_files


def detect_dependency_cycles(
    artifacts: Dict[str, Artifact], findings: List[Finding]
) -> None:
    visited: Set[str] = set()
    in_stack: Set[str] = set()

    def dfs(node: str, trail: List[str]) -> None:
        visited.add(node)
        in_stack.add(node)
        art = artifacts.get(node)
        if art:
            for dep in sorted(art.depends_on):
                if dep not in artifacts:
                    continue
                if dep in in_stack:
                    cycle_start = trail.index(dep) if dep in trail else 0
                    cycle = " -> ".join(trail[cycle_start:] + [dep])
                    findings.append(
                        Finding(
                            "ERROR",
                            "DEPENDENCY_CYCLE",
                            node,
                            f"Circular Depends-On relationship detected: {cycle}",
                        )
                    )
                elif dep not in visited:
                    dfs(dep, trail + [dep])
        in_stack.remove(node)

    for art_id in sorted(artifacts):
        if art_id not in visited:
            dfs(art_id, [art_id])


def validate_rtm_csv(
    rtm_path: Path,
    root: Path,
    artifacts: Dict[str, Artifact],
    has_artifact_files: bool,
    findings: List[Finding],
) -> Tuple[Set[str], Set[str]]:
    covered_in_rtm: Set[str] = set()
    rtm_artifact_files: Set[str] = set()
    if not rtm_path.exists():
        findings.append(
            Finding(
                "WARNING",
                "RTM_MISSING",
                str(rtm_path.relative_to(root)) if rtm_path.is_relative_to(root) else str(rtm_path),
                "Master RTM CSV file not found",
            )
        )
        return covered_in_rtm, rtm_artifact_files

    required_cols = {
        "sys_req_id",
        "hlr_id",
        "arch_or_icd_id",
        "llr_or_des_id",
        "ticket_id",
        "code_artifacts",
        "verification_method",
        "verification_cases",
        "verification_result_id",
        "status",
    }

    rel_rtm = str(rtm_path.relative_to(root)) if rtm_path.is_relative_to(root) else str(rtm_path)
    with rtm_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            findings.append(Finding("ERROR", "RTM_SCHEMA", rel_rtm, "RTM CSV is empty"))
            return covered_in_rtm, rtm_artifact_files

        missing_cols = required_cols - set(reader.fieldnames)
        if missing_cols:
            findings.append(
                Finding(
                    "ERROR",
                    "RTM_SCHEMA",
                    rel_rtm,
                    f"RTM CSV missing required columns: {', '.join(sorted(missing_cols))}",
                )
            )
            return covered_in_rtm, rtm_artifact_files

        for row_idx, row in enumerate(reader, start=2):
            row_label = f"{rel_rtm}:L{row_idx}"
            for col in (
                "sys_req_id",
                "hlr_id",
                "hazard_or_risk_id",
                "arch_or_icd_id",
                "llr_or_des_id",
                "ticket_id",
                "verification_cases",
                "verification_result_id",
            ):
                val = (row.get(col) or "").strip()
                ids = extract_ids(val)
                covered_in_rtm.update(ids)
                for ref_id in sorted(ids):
                    if ref_id not in artifacts:
                        findings.append(
                            Finding(
                                "ERROR",
                                "RTM_DANGLING_ID",
                                row_label,
                                f"Column '{col}' references undefined ID '{ref_id}'",
                            )
                        )

            code_col = (row.get("code_artifacts") or "").strip()
            if code_col and code_col.upper() not in ("N/A", "NONE", "TBD"):
                for entry in [c.strip() for c in code_col.split(";") if c.strip()]:
                    file_part = entry.split("::")[0].strip()
                    rtm_artifact_files.add(file_part)
                    if has_artifact_files and not (root / file_part).exists():
                        findings.append(
                            Finding(
                                "ERROR",
                                "RTM_MISSING_CODE_FILE",
                                row_label,
                                f"RTM code_artifacts path does not exist: '{file_part}'",
                            )
                        )

    # Ensure every HLR, SSR, LLR, CFG, DER appears in RTM
    for art_id, art in sorted(artifacts.items()):
        if art.prefix in ("HLR", "SSR", "LLR", "CFG", "DER") and art_id not in covered_in_rtm:
            findings.append(
                Finding(
                    "ERROR",
                    "RTM_INCOMPLETE",
                    art_id,
                    f"{art.prefix} artifact is defined in {art.file_path} but missing from {rel_rtm}",
                )
            )

    return covered_in_rtm, rtm_artifact_files


def scan_config_directory(
    directory: Path,
    root: Path,
    rtm_files: Set[str],
    findings: List[Finding],
) -> Dict[str, Set[str]]:
    config_traces: Dict[str, Set[str]] = {}
    for fpath in iter_code_files(directory):
        rel_path = str(fpath.relative_to(root))
        try:
            text = fpath.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        is_exempt = bool(TRACE_EXEMPT_RE.search(text))
        found_ids: Set[str] = set()
        for match in TRACE_TAG_RE.finditer(text):
            found_ids.update(extract_ids(match.group(1)))
        for match in JSON_TRACE_RE.finditer(text):
            found_ids.update(extract_ids(match.group(1)))

        config_traces[rel_path] = found_ids

        if not found_ids and not is_exempt and rel_path not in rtm_files:
            findings.append(
                Finding(
                    "ERROR",
                    "UNTRACED_CONFIG",
                    rel_path,
                    "Config file has no @trace / _trace annotation, is not @trace-exempt, and is not listed in rtm.csv",
                )
            )
    return config_traces


def audit_project(
    root: Path,
    docs_dir: Path,
    tickets_dir: Path,
    src_dir: Path,
    config_dir: Path,
    tests_dir: Path,
    rtm_path: Path,
    require_verified: bool,
) -> Dict[str, object]:
    findings: List[Finding] = []
    artifacts: Dict[str, Artifact] = {}

    # 1. Discover markdown artifacts in docs and tickets
    md_files: List[Path] = []
    for search_dir in (docs_dir, tickets_dir):
        if search_dir.exists():
            md_files.extend(sorted(search_dir.rglob("*.md")))

    for md_path in md_files:
        for art in parse_markdown_file(md_path, root, findings):
            if art.artifact_id in artifacts:
                prev = artifacts[art.artifact_id]
                findings.append(
                    Finding(
                        "ERROR",
                        "DUPLICATE_ID",
                        art.artifact_id,
                        f"Duplicate ID defined in {art.file_path}:L{art.line_number} (previously in {prev.file_path}:L{prev.line_number})",
                    )
                )
            else:
                artifacts[art.artifact_id] = art

    if not artifacts:
        findings.append(
            Finding(
                "ERROR",
                "NO_ARTIFACTS",
                str(root),
                f"No canonical V-Model artifacts found under {docs_dir} or {tickets_dir}",
            )
        )

    # 2. Scan source & test files for @trace tags
    src_traces, _ = scan_code_directory(src_dir, root, "src", findings)
    test_traces, _ = scan_code_directory(tests_dir, root, "tests", findings)
    has_src_files = bool(src_traces)
    has_test_files = bool(test_traces)

    # Reverse index: ID -> set of src files / test files
    id_to_src: Dict[str, Set[str]] = defaultdict(set)
    for fpath, ids in src_traces.items():
        for ref_id in ids:
            id_to_src[ref_id].add(fpath)
            if ref_id not in artifacts:
                findings.append(
                    Finding(
                        "ERROR",
                        "DANGLING_CODE_TRACE",
                        fpath,
                        f"@trace references undefined ID '{ref_id}'",
                    )
                )

    id_to_tests: Dict[str, Set[str]] = defaultdict(set)
    for fpath, ids in test_traces.items():
        for ref_id in ids:
            id_to_tests[ref_id].add(fpath)
            if ref_id not in artifacts:
                findings.append(
                    Finding(
                        "ERROR",
                        "DANGLING_TEST_TRACE",
                        fpath,
                        f"@trace references undefined ID '{ref_id}'",
                    )
                )

    # 3. Validate markdown cross-references and build reverse maps
    children_of: Dict[str, Set[str]] = defaultdict(set)
    verified_by: Dict[str, Set[str]] = defaultdict(set)
    mitigated_by_map: Dict[str, Set[str]] = defaultdict(set)

    for art_id, art in sorted(artifacts.items()):
        all_refs = (
            art.traces_to
            | art.verifies
            | art.mitigates
            | art.mitigated_by
            | art.depends_on
            | art.milestone
            | art.safety_impact_ids
        )
        for ref_id in sorted(all_refs):
            if ref_id not in artifacts:
                findings.append(
                    Finding(
                        "ERROR",
                        "DANGLING_REFERENCE",
                        art_id,
                        f"References undefined ID '{ref_id}' in {art.file_path}:L{art.line_number}",
                    )
                )

        for parent in art.traces_to:
            children_of[parent].add(art_id)
        for target in art.verifies:
            verified_by[target].add(art_id)
        for haz in art.mitigates:
            mitigated_by_map[haz].add(art_id)
        for mit in art.mitigated_by:
            mitigated_by_map[art_id].add(mit)

    # 4. Backward Traceability (No orphans / no gold-plating)
    backward_rules: Dict[str, Tuple[Set[str], str]] = {
        "HLR": ({"SYS-REQ", "HAZ"}, "HLR must trace backward to SYS-REQ or HAZ"),
        "SSR": ({"SYS-REQ", "HAZ"}, "SSR must trace backward to SYS-REQ or HAZ"),
        "ARCH": ({"HLR", "SSR", "SYS-REQ", "DER"}, "ARCH must trace backward to HLR/SSR/SYS-REQ/DER"),
        "ICD": ({"SYS-REQ", "HLR", "SSR", "ARCH", "DER"}, "ICD must trace backward to SYS-REQ/HLR/SSR/ARCH/DER"),
        "LLR": ({"HLR", "SSR", "ARCH", "ICD", "DER"}, "LLR must trace backward to HLR/SSR/ARCH/ICD/DER"),
        "DES": ({"ARCH", "LLR", "ICD", "DER"}, "DES must trace backward to ARCH/LLR/ICD/DER"),
        "CFG": (
            {"SYS-REQ", "HLR", "SSR", "ARCH", "ICD", "LLR", "DES", "DER"},
            "CFG must trace backward to an upstream requirement, architecture, ICD, or design ID",
        ),
        "DER": ({"ARCH", "DES", "ADR", "LLR"}, "DER must trace backward to ARCH/DES/ADR/LLR"),
        "SPIKE": ({"RSK", "ARCH", "HLR", "HAZ"}, "SPIKE must trace backward to RSK/ARCH/HLR/HAZ"),
        "RFC": (
            {"SYS-REQ", "HLR", "SSR", "ARCH", "ICD", "LLR", "DES", "DER", "RSK", "TKT"},
            "RFC must trace backward to an upstream requirement, design, risk, or ticket ID",
        ),
    }

    for art_id, art in sorted(artifacts.items()):
        if art.prefix in backward_rules:
            allowed_parents, msg = backward_rules[art.prefix]
            parent_pool = art.traces_to | (art.mitigates if art.prefix == "SSR" else set())
            if not any(id_prefix(p) in allowed_parents for p in parent_pool):
                findings.append(Finding("ERROR", "ORPHAN_ARTIFACT", art_id, msg))

        if art.prefix == "TKT":
            if not (art.traces_to or art.verifies or art.milestone):
                findings.append(
                    Finding(
                        "ERROR",
                        "ORPHAN_TICKET",
                        art_id,
                        "Ticket (TKT) must trace to at least one requirement, design, risk, verification, or milestone ID",
                    )
                )

        # Verification artifact backward rules
        verify_rules: Dict[str, Tuple[Set[str], str]] = {
            "UT": ({"LLR", "DES", "DER", "CFG"}, "UT must verify at least one LLR, DES, DER, or CFG"),
            "IT": ({"ARCH", "ICD", "CFG"}, "IT must verify at least one ARCH, ICD, or CFG"),
            "ST": ({"HLR", "SSR", "HAZ", "DER"}, "ST must verify at least one HLR, SSR, HAZ, or DER"),
            "AT": ({"SYS-REQ", "HAZ"}, "AT must verify at least one SYS-REQ or HAZ"),
            "VR": ({"UT", "IT", "ST", "AT"}, "VR must verify at least one UT, IT, ST, or AT"),
        }
        if art.prefix in verify_rules:
            allowed_targets, msg = verify_rules[art.prefix]
            if not any(id_prefix(t) in allowed_targets for t in art.verifies):
                findings.append(Finding("ERROR", "ORPHAN_VERIFICATION", art_id, msg))

        if art.prefix == "VR" and art.result == "FAIL":
            findings.append(
                Finding(
                    "ERROR",
                    "VERIFICATION_FAILED",
                    art_id,
                    f"Verification Result {art_id} recorded Result: FAIL",
                )
            )

    # 5. Forward Traceability (Completeness)
    prefixes_present = {art.prefix for art in artifacts.values()}

    if {"HLR", "SSR"} & prefixes_present:
        for art_id, art in sorted(artifacts.items()):
            if art.prefix == "SYS-REQ" and art.allocated_to != "HARDWARE":
                if not any(id_prefix(c) in ("HLR", "SSR") for c in children_of[art_id]):
                    findings.append(
                        Finding(
                            "ERROR",
                            "UNALLOCATED_SYS_REQ",
                            art_id,
                            "SYS-REQ has no child HLR or SSR",
                        )
                    )

    if {"ARCH", "ICD"} & prefixes_present:
        for art_id, art in sorted(artifacts.items()):
            if art.prefix in ("HLR", "SSR"):
                if not any(id_prefix(c) in ("ARCH", "ICD", "LLR") for c in children_of[art_id]):
                    findings.append(
                        Finding(
                            "ERROR",
                            "UNALLOCATED_HLR",
                            art_id,
                            f"{art.prefix} has no child ARCH, ICD, or LLR",
                        )
                    )

    if "LLR" in prefixes_present:
        for art_id, art in sorted(artifacts.items()):
            if art.prefix in ("HLR", "SSR"):
                direct_llrs = [c for c in children_of[art_id] if id_prefix(c) == "LLR"]
                via_arch_llrs = [
                    gc
                    for c in children_of[art_id]
                    if id_prefix(c) in ("ARCH", "ICD")
                    for gc in children_of[c]
                    if id_prefix(gc) == "LLR"
                ]
                if not (direct_llrs or via_arch_llrs):
                    findings.append(
                        Finding(
                            "ERROR",
                            "UNDECOMPOSED_HLR",
                            art_id,
                            f"{art.prefix} is not decomposed into any LLR",
                        )
                    )

    for art_id, art in sorted(artifacts.items()):
        if art.prefix == "HAZ":
            mits = mitigated_by_map[art_id] | {
                c for c in children_of[art_id] if id_prefix(c) in ("SSR", "HLR", "ARCH")
            }
            if not any(id_prefix(m) in ("SSR", "HLR", "ARCH") for m in mits):
                findings.append(
                    Finding(
                        "ERROR",
                        "UNMITIGATED_HAZARD",
                        art_id,
                        "HAZ has no mitigating SSR, HLR, or ARCH",
                    )
                )

    if has_src_files:
        for art_id, art in sorted(artifacts.items()):
            if art.prefix == "LLR" and not id_to_src.get(art_id):
                findings.append(
                    Finding(
                        "ERROR",
                        "UNIMPLEMENTED_LLR",
                        art_id,
                        "LLR has no @trace link in any production source file under src/",
                    )
                )

    # 6. Verification & Validation Completeness
    v_severity = "ERROR" if require_verified else "WARNING"

    def has_passing_vr(test_case_ids: Iterable[str]) -> bool:
        for tc in test_case_ids:
            for vr_id in verified_by.get(tc, set()):
                vr_art = artifacts.get(vr_id)
                if vr_art and vr_art.prefix == "VR" and vr_art.result == "PASS":
                    return True
        return False

    verification_expectations = [
        ("LLR", {"UT"}, "LLR"),
        ("CFG", {"UT", "IT"}, "CFG"),
        ("ARCH", {"IT"}, "ARCH"),
        ("ICD", {"IT"}, "ICD"),
        ("HLR", {"ST"}, "HLR"),
        ("SSR", {"ST"}, "SSR"),
        ("HAZ", {"ST", "AT"}, "HAZ"),
        ("SYS-REQ", {"AT"}, "SYS-REQ"),
    ]
    for req_prefix, expected_v_prefixes, label in verification_expectations:
        for art_id, art in sorted(artifacts.items()):
            if art.prefix != req_prefix:
                continue
            if req_prefix == "SYS-REQ" and art.allocated_to == "HARDWARE":
                continue
            matching_cases = [
                v for v in verified_by.get(art_id, set()) if id_prefix(v) in expected_v_prefixes
            ]
            if not matching_cases:
                findings.append(
                    Finding(
                        v_severity,
                        "MISSING_VERIFICATION_CASE",
                        art_id,
                        f"{label} has no linked {'/'.join(sorted(expected_v_prefixes))} verification case",
                    )
                )
            elif not has_passing_vr(matching_cases):
                findings.append(
                    Finding(
                        v_severity,
                        "MISSING_PASSING_VR",
                        art_id,
                        f"{label} verification cases ({', '.join(sorted(matching_cases))}) lack a PASS VR-### record",
                    )
                )
            if has_test_files and matching_cases:
                if not any(id_to_tests.get(tc) for tc in matching_cases):
                    findings.append(
                        Finding(
                            v_severity,
                            "UNLINKED_TEST_CODE",
                            art_id,
                            f"{label} verification cases ({', '.join(sorted(matching_cases))}) are not referenced by @trace in tests/",
                        )
                    )

    # 7. Dependency cycle check
    detect_dependency_cycles(artifacts, findings)

    # 8. RTM CSV check & config directory scan
    _, rtm_artifact_files = validate_rtm_csv(
        rtm_path, root, artifacts, has_src_files or config_dir.exists(), findings
    )
    config_traces = scan_config_directory(config_dir, root, rtm_artifact_files, findings)
    for fpath, ids in config_traces.items():
        for ref_id in ids:
            if ref_id not in artifacts:
                findings.append(
                    Finding(
                        "ERROR",
                        "DANGLING_CONFIG_TRACE",
                        fpath,
                        f"@trace/_trace references undefined ID '{ref_id}'",
                    )
                )

    # Summary counts
    counts_by_prefix: Dict[str, int] = defaultdict(int)
    for art in artifacts.values():
        counts_by_prefix[art.prefix] += 1

    errors = [f for f in findings if f.severity == "ERROR"]
    warnings = [f for f in findings if f.severity == "WARNING"]

    return {
        "root": str(root),
        "summary": {
            "total_artifacts": len(artifacts),
            "counts_by_prefix": dict(sorted(counts_by_prefix.items())),
            "source_files_scanned": len(src_traces),
            "config_files_scanned": len(config_traces),
            "test_files_scanned": len(test_traces),
            "errors": len(errors),
            "warnings": len(warnings),
        },
        "findings": [
            {
                "severity": f.severity,
                "rule": f.rule,
                "artifact": f.artifact,
                "message": f.message,
            }
            for f in findings
        ],
    }


def render_markdown(report: Dict[str, object]) -> str:
    summary = report["summary"]
    findings = report["findings"]
    assert isinstance(summary, dict)
    assert isinstance(findings, list)

    verdict = "PASS" if summary["errors"] == 0 else "FAIL"
    lines = [
        "# V-Model Bidirectional Traceability Audit Report",
        "",
        f"- **Workspace Root**: `{report['root']}`",
        f"- **Verdict**: **{verdict}** (`{summary['errors']}` errors, `{summary['warnings']}` warnings)",
        f"- **Total Artifacts Indexed**: `{summary['total_artifacts']}`",
        f"- **Source Files Scanned**: `{summary['source_files_scanned']}`",
        f"- **Config Files Scanned**: `{summary['config_files_scanned']}`",
        f"- **Test Files Scanned**: `{summary['test_files_scanned']}`",
        "",
        "## Artifact Inventory",
        "",
        "| Prefix | Count |",
        "| :--- | ---: |",
    ]
    counts = summary["counts_by_prefix"]
    assert isinstance(counts, dict)
    if counts:
        for prefix, count in counts.items():
            lines.append(f"| `{prefix}` | {count} |")
    else:
        lines.append("| *(none)* | 0 |")

    lines.extend(["", "## Findings", ""])
    if not findings:
        lines.append("All bidirectional traceability checks passed with zero findings.")
    else:
        lines.extend(
            [
                "| Severity | Rule | Artifact / File | Message |",
                "| :--- | :--- | :--- | :--- |",
            ]
        )
        for item in findings:
            lines.append(
                f"| `{item['severity']}` | `{item['rule']}` | `{item['artifact']}` | {item['message']} |"
            )

    return "\n".join(lines) + "\n"


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit bidirectional V-Model traceability across docs, tickets, code, tests, and RTM."
    )
    parser.add_argument("--root", default=".", help="Project root directory (default: .)")
    parser.add_argument("--docs-dir", default="docs/v-model", help="Relative path to V-Model docs")
    parser.add_argument("--tickets-dir", default="tickets", help="Relative path to issue tickets")
    parser.add_argument("--src-dir", default="src", help="Relative path to production source code")
    parser.add_argument("--config-dir", default="config", help="Relative path to versioned parameter/config data")
    parser.add_argument("--tests-dir", default="tests", help="Relative path to tests")
    parser.add_argument("--rtm", default="docs/v-model/rtm.csv", help="Relative path to master RTM CSV")
    parser.add_argument(
        "--require-verified",
        action="store_true",
        help="Treat missing verification cases, unlinked test code, or missing PASS VR records as errors",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero on warnings as well as errors",
    )
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format (default: markdown)",
    )
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    if not root.exists():
        print(f"Error: root directory does not exist: {root}", file=sys.stderr)
        return 2

    report = audit_project(
        root=root,
        docs_dir=root / args.docs_dir,
        tickets_dir=root / args.tickets_dir,
        src_dir=root / args.src_dir,
        config_dir=root / args.config_dir,
        tests_dir=root / args.tests_dir,
        rtm_path=root / args.rtm,
        require_verified=args.require_verified,
    )

    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(render_markdown(report), end="")

    summary = report["summary"]
    assert isinstance(summary, dict)
    if summary["errors"] > 0:
        return 1
    if args.strict and summary["warnings"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
