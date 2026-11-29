# Referencia peruana para evaluación externa

## Baseline congelado

Para una cohorte externa, usar la base peruana curada y los pesos v5
de la transferencia privada. Identificar ambos por su manifiesto SHA-256.

| Componente | Referencia |
| --- | --- |
| Base fuente peruana | Dataset/Filtered/final/GeoNormML_training_curated.xlsx, 2.755 IDs |
| Copia tabular | GeoNormML_training_curated.csv, con hash en el archivo audit.json de la misma base |
| Generación de modelos | partition_stability_v5_20261027, con frozen_plan.json y transfer_manifest.json |
| Volcánico | HistGradientBoosting balanced15, 12 variables, ajuste final sobre 1.725 muestras |
| Plutónico | RandomForest reference_leaf3, 41 variables, ajuste final sobre 976 muestras |
| Motor del modelo plutónico | GeoNormPy 1.1.0, Verma2003 1.0, fracción férrica 0,15, calcita, Ap + FAp |

Los archivos candidate.joblib de VOL y PLU son los pesos originales. Para el
SDK se usan los manifiestos de los adaptadores privados de la auditoría de
paridad, que identifican sus pesos, clases, variables y contrato de entrada.
Verificar el hash antes de cargar los pesos. El paquete instalado aporta el
motor y la API. La transferencia privada aporta datos y pesos.

## Referencias históricas

| Referencia encontrada | Generación o uso |
| --- | --- |
| CPG XXIII y 2.707 muestras en documentación antigua | Estudio histórico Legacy |
| GeoNormML_training_clean.xlsx de 2.651 filas | Experimento restrictivo archivado |
| CURRENT_GENERATION y exportador artifacts/official_models | Baseline agrupado histórico curated_grouped_v2 |
| v3 / v4 | Comparaciones exploratorias previas a v5 |

Cada cohorte externa vive en una carpeta de ejecución propia. Registrar ahí
su origen, su mapa de columnas, las reglas de elegibilidad y los hashes del
baseline que se usaron. Mantener la distinción entre resultados del selector
interno v5 y resultados externos del modelo congelado.

[Auditoría de la base](revisiones/curated_baseline_correction_20260920.md) ·
[Decisión v5](revisiones/adopcion_petropyqapf_v5_20261027.md) ·
[Paridad del SDK y los modelos congelados](revisiones/installed_sdk_v5_parity_20261102.md) ·
[Protocolo externo](EXTERNAL_VALIDATION.md).
