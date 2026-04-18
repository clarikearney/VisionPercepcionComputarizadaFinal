"""Utilidades para cargar y explorar volúmenes CT del dataset PENGWIN."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import SimpleITK as sitk


SACRUM_RANGE = (1, 10)
LEFT_HIP_RANGE = (11, 20)
RIGHT_HIP_RANGE = (21, 30)

STRUCTURE_RANGES = {
    "sacro": SACRUM_RANGE,
    "cadera_izq": LEFT_HIP_RANGE,
    "cadera_der": RIGHT_HIP_RANGE,
}


def load_volume(path: str | Path) -> tuple[np.ndarray, dict]:
    """Lee un volumen .mha y devuelve el array (z, y, x) y metadatos físicos.

    El orden de los ejes en el array numpy devuelto por GetArrayFromImage es
    (z, y, x), mientras que SimpleITK usa (x, y, z) para spacing/size/origin.
    """
    img = sitk.ReadImage(str(path))
    array = sitk.GetArrayFromImage(img)
    meta = {
        "spacing_xyz": img.GetSpacing(),
        "origin_xyz": img.GetOrigin(),
        "direction": img.GetDirection(),
        "size_xyz": img.GetSize(),
        "shape_zyx": array.shape,
        "dtype": str(array.dtype),
    }
    return array, meta


def list_cases(images_dir: str | Path, labels_dir: str | Path) -> list[dict]:
    """Empareja cada imagen con su label por nombre de archivo."""
    images_dir = Path(images_dir)
    labels_dir = Path(labels_dir)
    cases = []
    for img_path in sorted(images_dir.glob("*.mha")):
        label_path = labels_dir / img_path.name
        cases.append(
            {
                "case_id": img_path.stem,
                "image_path": img_path,
                "label_path": label_path if label_path.exists() else None,
            }
        )
    return cases


def count_fragments(label_array: np.ndarray) -> dict[str, int]:
    """Cuenta fragmentos únicos presentes por estructura en un volumen de labels."""
    unique_labels = set(np.unique(label_array).tolist()) - {0}
    counts = {}
    for name, (lo, hi) in STRUCTURE_RANGES.items():
        counts[name] = sum(1 for v in unique_labels if lo <= v <= hi)
    counts["total"] = sum(counts.values())
    return counts


def summarize_case(case: dict) -> dict:
    """Resumen por caso: shape, spacing, rango HU, fragmentos por estructura."""
    img_array, img_meta = load_volume(case["image_path"])
    summary = {
        "case_id": case["case_id"],
        "shape_zyx": img_meta["shape_zyx"],
        "spacing_xyz": img_meta["spacing_xyz"],
        "hu_min": float(img_array.min()),
        "hu_max": float(img_array.max()),
        "hu_mean": float(img_array.mean()),
    }
    if case["label_path"] is not None:
        label_array, _ = load_volume(case["label_path"])
        summary.update(count_fragments(label_array))
        summary["has_labels"] = True
    else:
        summary["has_labels"] = False
    return summary
