# CVAT auto-annotation function: outlines each carton and mailer as a polygon.
#
# WHAT THIS IS
# A YOLO11s-seg model (Ultralytics) fine-tuned for this demo on the 201 train images of the public
# RoboPick new v1 dataset (CC BY 4.0). It is the same model that drew the first-pass outlines
# already in the restored project. The weights ship next to this file: parcel_seg_yolo11s.pt.
# It was trained on one public pick cell over two days, not on your cells, so it will do worse on
# your images. It stands in for your own model. See README.md in this folder for how it scores.
#
# HOW IT RUNS
# bash scripts/auto_annotate.sh runs this file on your machine through `cvat-cli task auto-annotate`
# (open-source CVAT, free) and uploads the outlines to the task.
#
# YOUR OWN MODEL
# Any Ultralytics segmentation model with the labels carton and mailer works as is:
#   WEIGHTS=/path/to/your_model.pt bash scripts/auto_annotate.sh
# For another framework, change __init__ and detect below. Return polygons with label ids from
# `spec`; the label names must match the CVAT project (carton, mailer).
#
# License: Ultralytics and the YOLO11 weights are AGPL-3.0. Fine for evaluating CVAT; review the
# AGPL terms, or use your own model, before building it into a product. See LICENSES.md.
from __future__ import annotations

import os
from pathlib import Path

import numpy as np
import PIL.Image

import cvat_sdk.auto_annotation as cvataa

DEFAULT_WEIGHTS = os.environ.get("WEIGHTS") or str(Path(__file__).with_name("parcel_seg_yolo11s.pt"))
DEFAULT_CONF = 0.4  # the confidence the demo used; 0.25 found 2 more items but drew 13 more extras
SIMPLIFY_EVERY = 2  # keep every 2nd contour point so outlines stay easy to edit


class ParcelSegFunction:
    def __init__(self, weights: str = DEFAULT_WEIGHTS, conf: float = DEFAULT_CONF) -> None:
        from ultralytics import YOLO

        self.model = YOLO(weights)
        self.conf = conf

    @property
    def spec(self) -> cvataa.DetectionFunctionSpec:
        # Label names come from the model (carton, mailer) and must match the CVAT project.
        return cvataa.DetectionFunctionSpec(
            labels=[cvataa.label_spec(name, int(idx), type="polygon") for idx, name in self.model.names.items()],
        )

    def detect(self, context: cvataa.DetectionFunctionContext, image: PIL.Image.Image):
        conf = self.conf if context.conf_threshold is None else context.conf_threshold
        result = self.model.predict(source=image.convert("RGB"), conf=conf, verbose=False, max_det=300)[0]
        if result.masks is None:
            return []
        shapes = []
        for cls, contour in zip(result.boxes.cls.tolist(), result.masks.xy):
            pts = np.asarray(contour)[::SIMPLIFY_EVERY]
            if len(pts) < 3:  # a polygon needs at least three points
                continue
            shapes.append(cvataa.polygon(int(cls), pts.flatten().tolist()))
        return shapes


def create(weights: str = DEFAULT_WEIGHTS, conf: float = DEFAULT_CONF) -> ParcelSegFunction:
    return ParcelSegFunction(weights=weights, conf=conf)
