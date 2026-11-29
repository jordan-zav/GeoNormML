<p align="center"><strong>English</strong> · <a href="README.es.md">Español</a></p>

[Peru baseline and frozen model references](docs/BASELINE_PERU.md).

# GeoNormML

**Geochemical classification of igneous rocks.** GeoNormML combines whole-rock
chemistry, CIPW normative minerals and, in experimental runs, spatial context.
It supports data preparation, model comparison and documented validation.

[![Version 0.1.0](https://img.shields.io/badge/version-0.1.0-2563eb)](pyproject.toml)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&logoColor=white)](https://www.python.org/)
[![GeoNormPy](https://img.shields.io/badge/normative%20engine-GeoNormPy-0f766e)](https://github.com/jordan-zav/GeoNormPy)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-0f766e)](LICENSE)

[Installation](#installation) · [Current model evaluation](#current-model-evaluation) ·
[Work guide (Spanish)](docs/GUIA_DE_TRABAJO.md) · [Documentation](docs/README.md) ·
[Script catalogue](scripts/README.md)

> [!IMPORTANT]
> The repository contains research code and documentation. Source datasets and
> trained weights are kept separately under their applicable access conditions.

## Current model evaluation

PetroPyQAPF adopted the frozen v5 models on **27 October 2026**. The metrics
evaluate the model-selection procedure using internal nested validation in
which related samples were kept together.

| Domain | Model adopted in PetroPyQAPF | Features | Eligible samples | Mean accuracy | Mean macro-F1 |
| --- | --- | ---: | ---: | ---: | ---: |
| Volcanic | HistGradientBoosting (balanced15) | 12 | 1,725 | 74.6% | 0.635 |
| Plutonic | RandomForest (reference_leaf3) | 41 | 976 | 53.1% | 0.389 |

Independent evaluation of the final refitted models and external probability
calibration are pending. The plutonic model supports interpretation alongside
formal modal QAPF classification. [Adoption decision and limits](docs/revisiones/adopcion_petropyqapf_v5_20261027.md)

The plutonic configuration uses GeoNormPy 1.1.0 with the Verma 2003 profile
(version 1.0), a fixed ferric iron fraction of 0.15, calcite as the carbonate
assumption and Ap + FAp for apatite. Neither deployed model uses coordinates.

### How these scores relate to the congress results

The congress study reported **accuracy**. Macro-F1 averages the F1 scores of
individual classes with equal weight. The audit reproduced the historical
protocol and calculated both metrics from its predictions.

| Domain | Congress protocol: accuracy | Congress protocol: macro-F1 |
| --- | ---: | ---: |
| Volcanic | 80.5% | 0.750 |
| Plutonic | 58.1% | 0.386 |

In the controlled volcanic audit, switching from row-wise to grouped validation
on the same 1,410 training samples reduced accuracy from **80.1% to 76.2%**
and macro-F1 from **0.742 to 0.644**. Row-wise splits shared 25–31 sample groups
per fold between training and validation. Grouped splits shared zero. In the
plutonic audit, changing the features and evaluation population explained the
main accuracy differences studied. [Protocol audit](docs/revisiones/causas_metricas_20261026.md) ·
[Conference and software citation](CITATION.cff)

### Dataset coverage

The curated source contains **2,755 sample IDs**. The v5 comparison covered
2,701 eligible samples. The remaining 54 records are retained and documented.
The [dataset audit](docs/revisiones/curated_baseline_correction_20260920.md)
explains which repeated rows were introduced by spatial joins and why the
2,651-row filtering experiment remains separate.

## Generations and historical evidence

- **CPG XXIII Legacy:** the technical paper and its historical figures remain unchanged.
- **curated_grouped_v2:** historical grouped baseline, volcanic XGBoost and
  plutonic RandomForest, both combined_core. Its reserved holdout was later
  inspected and included in subsequent final fits; it is not a fresh blind test.
- **v3 and v4:** candidate and expanded nested comparisons. Their reports preserve
  the population, selection space and limitations of each dated experiment.
- **v5:** repeated partition/fold diagnostics and the explicit operational adoption
  above. The final refit uses all eligible observations and creates no new
  evaluation score.

The historical export scripts and CURRENT_GENERATION constant retain their
existing baseline identity for compatibility. The additive operational_adoption
entry in generation_catalog(include_operational=True) identifies the adopted v5 application contract;
installing this package does not copy private weights or change application models.

See [current status and remaining work](docs/STATUS.md),
[model-alternative study](docs/revisiones/estabilidad_y_alternativas_20261027.md),
[expanded comparison](docs/revisiones/comparacion_ampliada_20261027.md), and
[Legacy protocol analysis](docs/revisiones/causas_metricas_20261026.md).

## Workflow and limits

~~~text
Whole-rock chemistry + independent petrographic labels
                 -> quality and provenance checks
                 -> explicit GeoNormPy profile and iron policy
                 -> grouped feature/model selection
                 -> frozen artifact and input contract
                 -> independent external evaluation (pending)
~~~

Nested grouped comparisons and partition-sensitivity studies have already been
executed. Their internal folds are not independent geological regions or an
external test set. Better normative mass closure does not establish better rock
classification. Keep preprocessing inside training folds, record class coverage
and retain every original sample in traceability records.

The next scientific step is a genuinely independent evaluation, following the
[external evaluation plan](docs/EXTERNAL_VALIDATION.md), before any new claim of
regional transfer or external calibration. No new research models were trained
for the dependency and documentation update.

## Capabilities

| Area | Included work |
| --- | --- |
| Data preparation | Name normalization, quality filters, stable IDs and training-ready tables |
| Petrological context | Rock-type harmonization and CIPW normative features generated with GeoNormPy |
| Spatial context | Spatial joins and contextual features for geographically aware experiments |
| Modeling | Scikit-learn and XGBoost benchmarks, evaluation and final-model export |
| Interpretation | Confusion matrices, SHAP summaries, TAS comparisons and reliability dashboards |
| Reproducibility | Scripted stages, documented feature decisions and transfer bundles |

## Inputs and outputs

### Expected inputs

- tabular whole-rock major-element analyses;
- petrographic or lithological labels with documented provenance;
- optional coordinates or GIS layers for spatial features; and
- an explicit project configuration and local data paths.

### Generated artifacts

- cleaned and training-ready tabular datasets;
- benchmark metrics and confusion matrices;
- SHAP and feature-importance figures;
- serialized model bundles; and
- technical and publication-ready figures.

Generated datasets and models must retain the lineage of their input records.
Spatial joins and CIPW values are derived features, not independent geological
observations.

## Data sources

Original datasets, intermediate tables and serialized trained models are not
distributed in this repository. Obtain source data from their providers and
retain query parameters, dates, source references and applicable terms.

- [GEOROC](https://georoc.eu): database-query compilations use CC BY-SA 4.0.
  Cite GEOROC and the original sample references; datasets in the separate
  GEOROC Data Repository may have provider-specific terms. Follow the
  [official citation and licensing guidance](https://georoc.eu/georoc/cite.asp).
- [INGEMMET / GEOCATMIN](https://geocatmin.ingemmet.gob.pe): consult the
  institutional lithogeochemical and geological data services, cite INGEMMET
  and check the terms of the specific dataset. This repository does not
  redistribute that database or grant rights to third-party data.

Place authorized files in the ignored local Dataset directory or configure
GEONORMML_DATASET_PATH. Regeneration is an explicit processing/training task,
not a side effect of installing this package or merging these branches.

## Installation

For portable paths, model registration, trusted loading and CSV prediction, see
the [installed application guide](docs/USAGE.md). The CLI includes a complete
synthetic example and the Python API preserves per-row rejection information.

Install a published release with python -m pip install geonormml==0.1.0.
The [release procedure](docs/PUBLISHING.md) describes candidate checks and explicit
publication. GeoNormPy 1.1.0 is installed as its exact dependency.

GeoNormML and GeoNormPy are separate projects. Use an isolated Python 3.11
environment under the resource directory configured for your machine:

    python -m pip install -r requirements.txt
    python -m pip check
    python -m pytest -q

If this machine has DEVRESOURCES_RUN.cmd, run commands through that local
launcher to preserve workspace locks and session-specific temporary paths.
The launcher itself is not distributed. The [work guide](docs/GUIA_DE_TRABAJO.md)
lists the environment locations used on the PC and laptop; do not copy one
machine's path blindly to another.

The reusable package can then be imported as <code>geonormml</code>. Full pipeline runs
also require the private local datasets referenced by the project scripts.

requirements.txt installs this project and the released GeoNormPy 1.1.0.
constraints-py311.txt records the tested scientific dependencies. No neighboring
repository is required. For coordinated engine development, explicitly use
requirements-local.txt with a GeoNormPy 1.1.0 checkout at ../GeoNormPy.

### Historical baseline pipeline

These commands reproduce the historical baseline. They can prepare data, fit
models and write outputs; they are not required to install or test the package.
They do not perform the adopted v5 application integration.

~~~powershell
python -m scripts.clean_dataset --input "<spatial v5.xlsx>" --reference "<curated v4.xlsx>"
python -m scripts.build_modeling_artifacts
python -m scripts.validate_models
python -m scripts.export_official_models
python -m scripts.generate_shap_plots
~~~

Cleaning creates <code>Dataset/Filtered/final/GeoNormML_training_curated.xlsx</code>, a CSV,
spatial-repeat audit, retained-review table and SHA-256 manifest. It checks the
reference workbook's IDs and original values before writing. By default no
curated sample is removed for duplicate chemistry, conflicting labels or CIPW
balance warnings. <code>--policy restricted_experiment</code> requires a separate output
and cannot be reused as the official pipeline input. Cleaning never overwrites its input or an
existing output. Set <code>GEONORMML_DATASET_PATH</code> to use another audited workbook;
set <code>GEONORMML_ARTIFACTS_DIR</code> to redirect generated artifacts. Export defaults
to the two geochemical baselines. <code>--include-spatial</code> adds experimental spatial
models, requiring separate geographic validation. Pipeline steps 8 and 9 now
export first, then explain those exact models with SHAP.

### Clean working copy

Keep source code, scientific documentation and conference materials in this
repository. Keep <code>Dataset/</code>, generated <code>artifacts/</code>, virtual environments,
caches, temporary reports and local credentials outside version control.
GeoNormPy remains a separate, versioned dependency (1.1.0). A sibling checkout is optional; use requirements-local.txt only for paired development. Existing local training
datasets and exports are not needed to build the Python package; they are
required to run the corresponding research stages.

## Pipeline entry points

| Script | Purpose |
| --- | --- |
| <code>scripts/run_pipeline.py</code> | Coordinate the main processing stages |
| <code>scripts/create_training_ready_dataset.py</code> | Build the modeling table |
| <code>scripts/run_ml_benchmark.py</code> | Compare candidate models |
| <code>scripts/export_official_models.py</code> | Export selected model artifacts |
| <code>scripts/generate_shap_plots.py</code> | Produce model-interpretation figures |
| <code>scripts/generate_reliability_dashboard.py</code> | Summarize reliability evidence |

Individual scripts expose the exact local file arguments and assumptions for
their stage. Review them before running against a new dataset.

## Scientific documentation

- [Dataset traceability](docs/metodologia/dataset_traceability.md)
- [Modeling pipeline](docs/metodologia/modeling_pipeline_bootstrap.md)
- [Implemented petrological features](docs/metodologia/implemented_petrological_features.md)
- [Spatial features and SHAP](docs/metodologia/implemented_spatial_features_and_shap.md)
- [Final model decision](docs/revisiones/feature_context_experiment_and_final_model_decision.md)

## Repository map

| Path | Contents |
| --- | --- |
| <code>src/geonormml</code> | Reusable data, feature, split and modeling modules |
| <code>scripts</code> | Preparation, modeling, evaluation and export commands |
| <code>docs/metodologia</code> | Dataset provenance, features and processing methodology |
| <code>docs/revisiones</code> | Baseline correction, audits and scientific decisions |
| <code>docs/informes</code> | Historical project reports |
| <code>docs/publicaciones</code> | Abstracts and manuscript drafts |
| <code>docs/*.jpg</code> | Existing source illustrations used by the poster builders |
| <code>poster_cpg23</code> | Conference-poster builders, configurations and previews |

## Project status

Version 0.1.0 is an active research baseline. Model performance is meaningful
only for the documented dataset, label taxonomy and validation split; it must
not be generalized to new regions or sample populations without external
validation. The regression suite covers cleaning, spatial overlaps, sample-group
separation, exports, missing-data handling and estimator serialization. It does
not establish geological validity or geographic transferability.

## License

GeoNormML is distributed under the [GNU General Public License v3.0](LICENSE).

## Author and contact

Jordan Zavaleta — GisGeo Dev<br>
[jordanzav@gisgeo.dev](mailto:jordanzav@gisgeo.dev) · [gisgeo.dev](https://gisgeo.dev)

## CIPW profile comparison and two-machine integration

The laptop contributes compare_cipw_profiles.py and report_cipw_profile_comparison.py.
The first performs an explicit research experiment with new estimator fits;
it is not a read-only validator and is not run on installation or merge.
The second checks saved predictions and renders the dated 26 October report.
It is not a generic report for arbitrary future experiments.

Both commands expose --help. The comparison requires an explicit GeoNormPy
source path and a new output directory; the report requires the completed
experiment directory. Local data, splits and trusted model bundles are
prerequisites and are not downloaded automatically.

    python -m scripts.compare_cipw_profiles --help
    python -m scripts.report_cipw_profile_comparison --help

See the [integration record](docs/revisiones/integracion_dos_pc_20261026.md).
No models were trained or replaced while integrating the branches.
