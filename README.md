# Segmentación de Fragmentos Óseos Pélvicos en CT

Trabajo final de Visión y Percepción Computarizada — MIA, UdeSA.

## Problema

Segmentación automática de fragmentos óseos de pelvis a partir de volúmenes CT, incluyendo casos de fracturas complejas con múltiples fragmentos desplazados. Los métodos manuales son lentos, costosos y presentan alta variabilidad inter-observador.

## Dataset

[PENGWIN Grand Challenge](https://pengwin.grand-challenge.org/data/) — 100 tomografías computarizadas anonimizadas con anotaciones expertas.

**Estructuras anotadas:**
- Sacro
- Hueso de la cadera izquierda
- Hueso de la cadera derecha

Cada estructura puede presentar hasta 10 fragmentos (1 si no hay fractura).

**Etiquetas:**
| Valor | Estructura |
|-------|------------|
| 0 | Fondo |
| 1–10 | Fragmentos del sacro |
| 11–20 | Fragmentos de la cadera izquierda |
| 21–30 | Fragmentos de la cadera derecha |

## Estructura del proyecto

```
.
├── data/           # Dataset PENGWIN (no versionado)
├── notebooks/      # Exploración y análisis
├── src/            # Código fuente (preproc, modelo, train, eval)
├── outputs/        # Modelos entrenados y predicciones (no versionado)
├── requirements.txt
└── README.md
```

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Plan de trabajo

1. **Preprocesamiento:** resampling a spacing uniforme, clipping de HU al rango óseo, normalización, extracción de parches 3D.
2. **Modelo:** segmentación semántica 3D (baseline U-Net / nnU-Net) sobre 4 clases (fondo + 3 estructuras) con post-procesamiento de instancias vía connected components para separar fragmentos.
3. **Entrenamiento:** loss combinada Dice + CrossEntropy, data augmentation 3D.
4. **Evaluación:** Dice por clase, IoU, métricas oficiales del challenge.

## Autores

- Clara Kearney — ckearney@udesa.edu.ar
- Valentino Pivotto — vpivotto@udesa.edu.ar
- Franco Moscato — fmoscato@udesa.edu.ar
