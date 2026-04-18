# Dataset PENGWIN

## Descarga

El dataset se descarga desde [Zenodo](https://zenodo.org/records/10927452) (Task 1 — CT Segmentation):

- `PENGWIN_CT_train_images_part1.zip` (3.9 GB)
- `PENGWIN_CT_train_images_part2.zip` (3.6 GB)
- `PENGWIN_CT_train_labels.zip` (33.3 MB)

## Estructura esperada después de descomprimir

```
data/
├── raw/
│   ├── PENGWIN_CT_train_images/   # 100 volúmenes .mha (imágenes CT)
│   └── PENGWIN_CT_train_labels/   # 100 volúmenes .mha (etiquetas 0–30)
└── processed/                      # (generado por preprocesamiento)
```

## Formato

- **Imágenes y etiquetas:** `.mha` (MetaImage, ITK) — se leen con `SimpleITK`.
- **Etiquetas:** valores enteros 0–30:
  - 0 = fondo
  - 1–10 = fragmentos del sacro
  - 11–20 = fragmentos de la cadera izquierda
  - 21–30 = fragmentos de la cadera derecha
