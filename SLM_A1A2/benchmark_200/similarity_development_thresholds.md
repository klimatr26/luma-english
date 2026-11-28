# Similitud del banco final con umbrales de desarrollo

El cotejo posterior del 28 de noviembre de 2026 aplicó a los textos congelados
los umbrales del banco de desarrollo. Se normalizó el texto de cada caso
mediante `casefold`, extracción de palabras y unión con espacios. Se marcó un
par si coincidía exactamente tras la normalización o alcanzaba alguno de
estos umbrales.

| Medida | Umbral |
|---|---:|
| SequenceMatcher con `autojunk=False` | 0,60 |
| Jaccard de trigramas de palabras | 0,30 |
| Contención de trigramas de palabras | 0,55 |

La contención divide el tamaño de la intersección por el menor tamaño de los
dos conjuntos de trigramas. Dentro del banco final, SequenceMatcher recibe
primero el caso que aparece más tarde, como en su validador original.

| Comparación | Pares | Marcados | Máx. SequenceMatcher | Máx. Jaccard | Máx. contención |
|---|---:|---:|---:|---:|---:|
| Interna, 200 casos | 19.900 | 0 | 0,5232 | 0,0962 | 0,1786 |
| Frente a los 120 y los 40 anteriores | 32.000 | 0 | 0,5070 | 0,0600 | 0,1200 |

El análisis cubre similitud léxica. Las paráfrasis requieren revisión editorial.
Estas comprobaciones leen los bancos versionados y emiten el resultado por
la salida estándar. Los SHA-256 de los tres insumos constan en la salida guardada.

```powershell
python SLM_A1A2/benchmark_200/recheck_similarity.py
```

[Script](recheck_similarity.py) · [Salida reproducida](similarity_development_thresholds.json) · [Validación original](validation.md)
