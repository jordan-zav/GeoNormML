import pandas as pd

from scripts.audit_external_cohort import audit_cohort


def observation(identifier, **overrides):
    return {
        "ID_Final": identifier, "Source": "independent", "LAB_ID": identifier,
        "ROCK TYPE": "VOL", "ROCK_NAME": "Basalt", "Label_Evidence": "petrographic",
        "SiO2": "50", "Al2O3": "15", "FeOT": "9", "MgO": "6", "CaO": "9",
        "Na2O": "2", "K2O": "1", "LOI": "-0.1", "Sum_Oxs": "98",
        "Q": "0", "Ne": "0", "Le": "0", "P2O5": "0.2", **overrides,
    }


def test_missing_alkalis_are_not_interpreted_as_low_alkalis():
    frame = pd.DataFrame([
        observation("001"),
        observation("002", Na2O="", K2O=""),
        observation("003", SiO2="inf", LOI="not measured", Label_Evidence="chemistry"),
        observation("004", LOI="6"),
    ])
    output = audit_cohort(frame)
    assert output[frame.columns].equals(frame)
    assert output.historical_status.tolist() == [
        "pass", "insufficient_input", "insufficient_input", "would_exclude",
    ]
    assert output.loc[1, "missing_core"] == "Na2O|K2O"
    assert output.loc[1, "missing_historical_inputs"] == "Na2O|K2O"
    assert output.loc[2, "missing_historical_inputs"] == "SiO2|LOI"
    assert output.loc[2, "invalid_numeric"] == "SiO2|LOI"
    assert output.loc[2, "label_evidence_status"] == "chemistry_derived"


def test_overlap_flags_preserve_leading_zero_ids_and_require_complete_chemistry():
    cohort = pd.DataFrame([
        observation("001"),
        observation("001", Na2O=""),
        observation("003", Source="other", LAB_ID="001"),
    ])
    reference = pd.DataFrame([observation("001")])
    output = audit_cohort(cohort, reference)
    assert output.repeated_id.tolist() == [True, True, False]
    assert output.core_match_in_baseline.dropna().tolist() == [True, True]
    assert pd.isna(output.loc[1, "core_match_in_baseline"])
    assert output.lab_match_in_baseline.tolist() == [True, True, False]
