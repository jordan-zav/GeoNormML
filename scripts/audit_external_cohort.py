"""Inventory an already harmonized whole-rock cohort before any model inference."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

import numpy as np
import pandas as pd

from geonormml.features import OXIDE_FEATURES_CORE
from geonormml.quality import CORE
from scripts.apply_quality_filter import recompute_quality_flag

HISTORICAL = ["SiO2", "LOI", "Sum_Oxs", "Na2O", "K2O", "Q", "Ne", "Le", "P2O5"]
NUMERIC = list(dict.fromkeys([*OXIDE_FEATURES_CORE, *HISTORICAL]))
REQUIRED = ["ID_Final", "Source", "LAB_ID", "ROCK TYPE", "ROCK_NAME"]
AUDIT_COLUMNS = [
    "input_record", "missing_core", "invalid_numeric", "repeated_id", "core_match_in_baseline",
    "lab_match_in_baseline", "label_evidence_status", "missing_historical_inputs",
    "historical_flag", "historical_status",
]


def numeric_values(frame):
    raw = frame.reindex(columns=NUMERIC).astype("string").fillna("").apply(lambda col: col.str.strip())
    numbers = raw.apply(pd.to_numeric, errors="coerce")
    finite = np.isfinite(numbers).fillna(False)
    return numbers.where(finite), raw.ne("") & ~finite


def exact_matches(frame, reference, columns):
    complete = frame[columns].notna().all(axis=1)
    known = reference[columns].dropna().drop_duplicates()
    keys = pd.MultiIndex.from_frame(known)
    result = pd.Series(pd.NA, index=frame.index, dtype="boolean")
    result.loc[complete] = pd.MultiIndex.from_frame(frame.loc[complete, columns]).isin(keys)
    return result


def audit_cohort(frame, reference=None):
    """Keep input rows in order and record warnings without altering reported assays."""
    missing = set(REQUIRED) - set(frame)
    if missing or set(AUDIT_COLUMNS) & set(frame):
        raise ValueError(f"Invalid cohort headers. Missing required columns: {sorted(missing)}")
    numbers, invalid = numeric_values(frame)
    identity = frame[REQUIRED].apply(lambda col: col.astype("string").str.strip().replace("", pd.NA))
    output = frame.copy()
    output["input_record"] = range(1, len(frame) + 1)
    output["missing_core"] = numbers[CORE].isna().apply(lambda row: "|".join(row.index[row]), axis=1)
    output["invalid_numeric"] = invalid.apply(lambda row: "|".join(row.index[row]), axis=1)
    output["repeated_id"] = identity.ID_Final.notna() & identity.duplicated("ID_Final", keep=False)
    if reference is None:
        output["core_match_in_baseline"] = pd.NA
        output["lab_match_in_baseline"] = pd.NA
    else:
        reference_numbers, _ = numeric_values(reference)
        output["core_match_in_baseline"] = exact_matches(numbers, reference_numbers, CORE)
        lab = ["Source", "LAB_ID"]
        reference_identity = reference[lab].apply(
            lambda col: col.astype("string").str.strip().replace("", pd.NA)
        )
        output["lab_match_in_baseline"] = exact_matches(identity, reference_identity, lab)
    evidence = frame.get("Label_Evidence", pd.Series("", index=frame.index)).astype("string").str.strip()
    output["label_evidence_status"] = "pending_review"
    output.loc[evidence.eq("petrographic") & identity["ROCK_NAME"].notna(), "label_evidence_status"] = (
        "reported_petrographic"
    )
    output.loc[evidence.eq("chemistry"), "label_evidence_status"] = "chemistry_derived"
    output.loc[identity["ROCK_NAME"].isna(), "label_evidence_status"] = "missing_label"

    missing_historical = numbers[HISTORICAL].isna()
    output["missing_historical_inputs"] = missing_historical.apply(
        lambda row: "|".join(row.index[row]), axis=1
    )
    assessable = ~missing_historical.any(axis=1)
    output["historical_flag"] = pd.Series(pd.NA, index=frame.index, dtype="Int64")
    output.loc[assessable, "historical_flag"] = recompute_quality_flag(numbers.loc[assessable])
    output["historical_status"] = output.historical_flag.map(
        {0: "pass", 1: "review", 2: "would_exclude"}
    ).fillna("insufficient_input")
    return output


def read_csv(path):
    content = path.read_bytes()
    source = content.decode("utf-8-sig")
    header = next(csv.reader(io.StringIO(source)), [])
    if not header or len(set(header)) != len(header):
        raise ValueError(f"Missing or repeated headers in {path.name}")
    frame = pd.read_csv(io.StringIO(source), dtype=str, keep_default_na=False)
    if frame.empty:
        raise ValueError(f"No data records in {path.name}")
    return frame, hashlib.sha256(content).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--reference", type=Path, help="Harmonized baseline CSV for exact overlap checks.")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    frame, input_hash = read_csv(args.input)
    reference, reference_hash = read_csv(args.reference) if args.reference else (None, None)
    if reference is not None:
        required_reference = {"Source", "LAB_ID", *CORE}
        if missing := required_reference - set(reference):
            parser.error(f"Missing reference fields: {sorted(missing)}")
    output = audit_cohort(frame, reference)
    args.output.mkdir(parents=True, exist_ok=False)
    coverage = output.groupby(
        ["ROCK TYPE", "ROCK_NAME", "label_evidence_status", "historical_status"], dropna=False, sort=True
    ).size().reset_index(name="rows")
    output.to_csv(args.output / "observations.csv", index=False)
    coverage.to_csv(args.output / "coverage.csv", index=False)
    core_matches = output.core_match_in_baseline.dropna()
    lab_matches = output.lab_match_in_baseline.dropna()
    summary = {
        "input_sha256": input_hash,
        "reference_sha256": reference_hash,
        "rows": len(output),
        "historical_status": output.historical_status.value_counts().to_dict(),
        "label_evidence_status": output.label_evidence_status.value_counts().to_dict(),
        "missing_core_rows": int(output.missing_core.ne("").sum()),
        "invalid_numeric_rows": int(output.invalid_numeric.ne("").sum()),
        "repeated_id_rows": int(output.repeated_id.sum()),
        "core_comparable_rows": len(core_matches),
        "lab_comparable_rows": len(lab_matches),
        "core_match_rows": None if core_matches.empty else int(core_matches.sum()),
        "lab_match_rows": None if lab_matches.empty else int(lab_matches.sum()),
    }
    (args.output / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
