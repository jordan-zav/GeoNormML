<p align="center"><a href="README.md">English</a> · <strong>Español</strong></p>

[Referencia peruana y modelos congelados](docs/BASELINE_PERU.md).

# GeoNormML

**Clasificación geoquímica de rocas ígneas.** GeoNormML combina química de roca
total, minerales normativos CIPW y, en ensayos exploratorios, contexto espacial.
Incluye preparación de datos, comparación de modelos y evaluación documentada.

[Instalación](#preparación-y-ejecución) · [Evaluación de los modelos actuales](#evaluación-de-los-modelos-actuales) ·
[Guía de trabajo](docs/GUIA_DE_TRABAJO.md) · [Documentación](docs/README.md) ·
[Catálogo de scripts](scripts/README.md)

> [!IMPORTANT]
> El repositorio contiene el código de investigación y su documentación. Los
> datos fuente y los pesos entrenados se conservan por separado conforme a sus
> condiciones de acceso.

## Evaluación de los modelos actuales

PetroPyQAPF adoptó los modelos congelados de v5 el **27 de octubre de 2026**.
Las métricas describen el procedimiento de selección mediante validación
interna anidada, manteniendo juntas las muestras relacionadas.

| Dominio | Modelo adoptado en PetroPyQAPF | Variables | Muestras elegibles | Exactitud media | Macro-F1 medio |
| --- | --- | ---: | ---: | ---: | ---: |
| Volcánicas | HistGradientBoosting (balanced15) | 12 | 1.725 | 74,6 % | 0,635 |
| Plutónicas | RandomForest (reference_leaf3) | 41 | 976 | 53,1 % | 0,389 |

La evaluación externa independiente de los pesos reajustados y la calibración
externa de probabilidades están pendientes. El modelo plutónico sirve de apoyo
a la interpretación y la clasificación modal QAPF conserva su función formal.
[Decisión de adopción y límites](docs/revisiones/adopcion_petropyqapf_v5_20261027.md)

La configuración plutónica usa GeoNormPy 1.1.0, el perfil Verma 2003
(versión 1.0), una fracción férrica fija de 0,15, calcita como supuesto para los
carbonatos y Ap + FAp para la apatita. Los modelos adoptados prescinden de las
coordenadas como predictores.

### Cómo se relacionan estas cifras con las del congreso

El trabajo del congreso informó **exactitud**. El macro-F1 promedia el F1 de
cada clase con el mismo peso. La auditoría reprodujo el protocolo histórico
y calculó ambas métricas a partir de sus predicciones.

| Dominio | Protocolo del congreso: exactitud | Protocolo del congreso: macro-F1 |
| --- | ---: | ---: |
| Volcánicas | 80,5 % | 0,750 |
| Plutónicas | 58,1 % | 0,386 |

En la auditoría de volcánicas, pasar de una validación por filas a una por
grupos con las mismas 1.410 muestras redujo la exactitud de **80,1 % a 76,2 %**
y el macro-F1 de **0,742 a 0,644**. La división por filas compartía entre 25 y
31 grupos por partición entre entrenamiento y validación. La división por
grupos eliminó ese solapamiento. En plutónicas, el cambio de variables y de
población evaluada explicó las principales diferencias de exactitud estudiadas.
[Auditoría de protocolos](docs/revisiones/causas_metricas_20261026.md) ·
[Referencia al congreso y cita del software](CITATION.cff)

### Cobertura de los datos

La base curada conserva **2.755 identificadores de muestra**. La comparación
v5 abarcó 2.701 muestras elegibles. Los 54 registros restantes se conservaron y
documentaron. La [auditoría de la base](docs/revisiones/curated_baseline_correction_20260920.md)
describe las filas repetidas que introdujeron los cruces espaciales y mantiene
el experimento de 2.651 filas como antecedente independiente.

## Versiones y evidencia histórica

- **CPG XXIII Legacy.** Conserva los resultados del trabajo técnico presentado
  en el XXIII Congreso Peruano de Geología. El perfil corregido de compatibilidad
  de GeoNormPy 1.1.0 es distinto del motor histórico 1.0.0.
- **curated_grouped_v2.** Referencia histórica con validación agrupada, XGBoost
  para volcánicas y RandomForest para plutónicas. Su prueba reservada se examinó
  y pasó a formar parte de reajustes posteriores.
- **v3 y v4.** Comparaciones anidadas de candidatos, con población y límites
  documentados en los informes de cada ronda.
- **v5.** Comparaciones de estabilidad y adopción operativa. El reajuste final
  usa las muestras elegibles de cada dominio. Su evaluación externa queda pendiente.

Consulta el [estado del proyecto](docs/STATUS.es.md), el
[estudio de estabilidad](docs/revisiones/estabilidad_y_alternativas_20261027.md)
y la [decisión sobre las versiones históricas](docs/revisiones/modelos_legacy_y_vigentes.md).
Los exportadores históricos y CURRENT_GENERATION conservan sus identificadores
por compatibilidad. El catálogo permite consultar el contrato de adopción
operativa por separado.

La [evaluación externa propuesta](docs/EXTERNAL_VALIDATION.md) requiere datos
independientes. La validación interna por grupos evalúa la separación de muestras
relacionadas y deja pendiente medir cuánto se generaliza entre regiones.

## Flujo de trabajo

1. Reúne química, etiquetas petrográficas, coordenadas y procedencia.
2. Revisa calidad, nombres e identificadores estables.
3. Calcula variables CIPW con GeoNormPy y, cuando corresponda, contexto espacial.
4. Separa grupos de muestras antes de comparar modelos.
5. Exporta modelos seleccionados, métricas y diagnósticos SHAP reproducibles.

Los productos incluyen tablas limpias, matrices de confusión, métricas, figuras
de importancia y paquetes de modelos. Las variables CIPW y las uniones
espaciales son derivadas; no constituyen observaciones geológicas independientes.

## Fuentes de datos

Las bases originales, tablas intermedias y modelos serializados no se distribuyen
aquí. Obtén los datos de sus proveedores y conserva consultas, fechas y fuentes.

- [GEOROC](https://georoc.eu): las compilaciones de consultas utilizan CC BY-SA
  4.0 y requieren atribución a GEOROC y las referencias originales de muestras.
  Los conjuntos del Data Repository pueden tener condiciones propias de su
  proveedor. Consulta la [guía oficial](https://georoc.eu/georoc/cite.asp).
- [INGEMMET / GEOCATMIN](https://geocatmin.ingemmet.gob.pe): consulta los
  servicios institucionales y las condiciones de cada conjunto; cita INGEMMET.
  Este repositorio no redistribuye la base ni concede derechos sobre datos ajenos.

Usa Dataset local, excluido de Git, o GEONORMML_DATASET_PATH. Regenerar tablas
y entrenar son operaciones explícitas, no parte de esta integración.

## Preparación y ejecución

La [guía del paquete instalado](docs/USAGE.es.md) explica rutas portables,
registro de modelos, carga con contrato y predicción CSV por CLI o API Python.
Incluye un ejemplo sintético completo y rechazos explícitos por fila.

Instala una versión publicada con python -m pip install geonormml==0.1.0.
La [guía de publicación](docs/PUBLISHING.md) describe la comprobación de candidatos
y la subida explícita. GeoNormPy 1.1.0 se instala como dependencia exacta.

GeoNormML y GeoNormPy son repositorios separados. Python 3.11 es el entorno
comprobado; prepara un entorno aislado usando los recursos existentes. El
archivo requirements.txt instala el proyecto y GeoNormPy 1.1.0 publicado.
constraints-py311.txt registra las dependencias científicas. No se necesita
una carpeta vecina; requirements-local.txt permite ese desarrollo opcional.

~~~powershell
python -m pip install -r requirements.txt
~~~

Para instalar directamente el paquete y las herramientas de desarrollo:

~~~powershell
python -m pip install -c constraints-py311.txt -e ".[dev]"
~~~

Para reproducir el pipeline histórico, con datos autorizados y rutas correctas:

~~~powershell
python -m scripts.clean_dataset --input "<spatial v5.xlsx>" --reference "<curated v4.xlsx>"
python -m scripts.build_modeling_artifacts
python -m scripts.validate_models
python -m scripts.export_official_models
python -m scripts.generate_shap_plots
~~~

La limpieza produce el libro curado, CSV, auditoría de repeticiones, tabla de
revisión y manifiesto SHA-256. No sobrescribe entradas ni salidas existentes.
GEONORMML_DATASET_PATH selecciona otro libro auditado y GEONORMML_ARTIFACTS_DIR
redirige productos. La política restricted_experiment exige una salida separada.
La exportación normal incluye los dos modelos geoquímicos; --include-spatial
añade modelos experimentales que requieren validación geográfica independiente.

## Documentación y organización

- [Trazabilidad](docs/metodologia/dataset_traceability.md).
- [Pipeline](docs/metodologia/modeling_pipeline_bootstrap.md).
- [Variables petrológicas](docs/metodologia/implemented_petrological_features.md).
- [Variables espaciales y SHAP](docs/metodologia/implemented_spatial_features_and_shap.md).
- [Decisión de modelos](docs/revisiones/feature_context_experiment_and_final_model_decision.md).

src/geonormml contiene los módulos reutilizables; scripts organiza las etapas;
docs separa metodología, revisiones, informes, publicaciones y figuras.
poster_cpg23 conserva material de congreso. Dataset, artifacts, entornos,
cachés y credenciales quedan fuera del control de versiones.

## Estado y límites

La versión 0.1.0 es una base de investigación activa. El rendimiento depende
del conjunto, las etiquetas y la partición documentados. Separar réplicas entre
folds no acredita transferencia espacial. Las pruebas de limpieza, exportación
y serialización no sustituyen validación geológica externa.

## Licencia y contacto

[GNU GPL v3](LICENSE). Jordan Zavaleta — GisGeo Dev.
[Correo](mailto:jordanzav@gisgeo.dev) · [Sitio web](https://gisgeo.dev).

## Comparación CIPW e integración entre equipos

La laptop aporta compare_cipw_profiles.py y report_cipw_profile_comparison.py.
El primero ajusta modelos experimentales: no es un verificador de solo lectura.
El segundo verifica predicciones guardadas y genera el informe fechado del
26 de octubre, no un informe genérico para experimentos futuros.
Ambos admiten --help y requieren datos y artefactos locales de procedencia fiable.
No se ejecutaron experimentos ni se sustituyeron modelos durante esta integración.
[Registro de integración](docs/revisiones/integracion_dos_pc_20261026.md).
