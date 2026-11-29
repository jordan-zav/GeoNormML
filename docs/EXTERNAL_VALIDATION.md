# External evaluation preparation

Status: prerequisites and protocol outline; not an executed external evaluation.
This document does not alter the frozen v3/v4/v5 experimental plans.

## Eligible evidence

Use a separately sourced cohort with traceable major-oxide units, analytical
totals, iron reporting conventions and independently assigned petrographic
labels. Record source, license, collection date, laboratory identifiers,
coordinates where available and the class-mapping decision. Normative chemistry
or the classifier itself must not generate the reference labels being evaluated.

Before eligibility decisions, check sample identifiers, source publications,
replicates and chemical duplicates against all prior development and final-fit
observations. Record uncertain matches for adjudication. A geographic holdout
formed after inspecting previous outcomes is a diagnostic, not automatically a
new independent cohort.

## Freeze before inference

Record hashes of the input cohort, labels, eligible population, model binaries,
feature names/order, engine version, CIPW profile, iron/carbonate policies,
preprocessing and class mapping. Use separate new output directories. Keep all
excluded or unsupported rows in coverage records with explicit reasons.

The adopted PLU contract is Verma2003 1.0 in GeoNormPy 1.1.0, fixed ferric
fraction 0.15, calcite assumption, Ap + FAp and the recorded category strings.
Preserve missing LOI/analytical totals for the trained imputer; measured negative
LOI remains valid. Loading an artifact alone does not verify this input contract.

Specify primary metrics, eligible classes, dependency groups, uncertainty method,
missing-label handling and any scientific acceptance criteria before reading
external model outcomes. Acceptance thresholds are not invented retrospectively
in this software integration task.

## Execute and report

Run the frozen predictor once per predeclared analysis. Do not refit on the test
cohort. Report the full confusion matrix, class support, per-class recall,
accuracy, macro F1, MCC and coverage of rejected or unsupported observations.
Report uncertainty respecting known sample/source groups and disclose small or
absent classes. List classes absent from training separately.

Examine probabilistic calibration with appropriate reliability and scoring
diagnostics. If calibration or abstention rules are fitted, use a separate
development cohort or a predeclared nested design; retain untouched final data.
Selecting a calibration or rejection threshold on the final test is tuning.

Separate the descriptive results by domain and source. Claims about transfer to
another region require an appropriate independent geographic design. Do not
translate the internal selector macro F1 into a per-sample confidence value.

## Current boundary

No new independent cohort was acquired or certified during this integration.
Synthetic integration tests exercise software only. The historical inspected
holdout and the final-fit population cannot close this scientific pending item.

## Cohort intake and QA/QC sensitivity

For each candidate, document the source release, license, checksum, analytical basis,
oxide units, treatment of detection limits, total definition and iron convention.
Archive a column map and preserve the source values. Convert inputs only when the
original convention is documented. A reported total, a dry normalized total and
a sum calculated from a specific list of oxides are distinct fields.

Keep three decisions visible per sample:

1. Technical applicability: numeric inputs, missing fields, compatibility with the
   frozen feature contract and, for PLU, whether the CIPW calculation completes.
2. Geological review: alteration evidence, suspect assays, replicates and any flag
   produced by the historical filter. High LOI or unusual chemistry is evidence
   for review in context.
3. Reference eligibility: independent label provenance, domain, comparable class,
   resolved overlap with development data and a documented dependency group.
   Exclude chemistry-derived labels from confirmatory classification metrics.

The preliminary inventory accepts a harmonized UTF-8 CSV with ID_Final, Source,
LAB_ID, ROCK TYPE and ROCK_NAME headers. Preserve leading zeros and use blank
cells for missing values. Standardize oxide names to model names, preserving
reported iron, totals and censoring qualifiers separately. Label_Evidence may
record petrographic or chemistry when the source justifies that classification.
Keep the citation and the original label in the source mapping. Blank or unknown
values remain pending review. Only populate Sum_Oxs after reconciling its analytical
definition. Supply Q, Ne and Le as normative values from the designated profile,
including an explicit zero when a completed calculation establishes phase absence.

Run python -m scripts.audit_external_cohort with --input CSV, --output NEW_DIRECTORY
and optionally --reference BASELINE_CSV. It writes observations.csv, coverage.csv
and summary.json. It retains all rows. The exact comparison checks source plus
laboratory ID and complete core chemistry. Missing comparison fields produce
blank results, and different source aliases or rounded values require additional
provenance checks. The historical flag is evaluated on complete numeric inputs. The per-row
missing_historical_inputs column lists values that prevented evaluation.
This avoids interpreting missing alkalis as measured zero, but means the audit
does not replay all historical decisions on incomplete samples. The inventory
does not by itself establish model applicability or label independence.

Before examining predictions, lock the reference labels, class map and complete
case comparisons. Use the full technically evaluable and independently labelled
population as the primary cohort, with QC flags retained. For the sensitivity
analysis, report coverage and metrics for historical pass/review, would-exclude
and insufficient-input rows. Compare the full cohort and the prespecified
historical subset, give class counts for both, and report a within-domain
breakdown by QC status to make changes in class mix visible. Compute predictions
once and reuse them across subsets. If the cohort lacks enough supported classes
or independent groups, report feasibility and coverage without claiming a stable
transfer estimate.

For thesis reporting, describe the protocol in Methods. A standalone results
chapter requires an eligible external cohort and enough class and group coverage
to estimate how QC affects both transfer and the population being evaluated.
