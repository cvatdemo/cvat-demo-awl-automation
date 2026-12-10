# Licenses and credit

## Photos and labels

RoboPick new dataset (v1, 2024-07-08) by Robopick on Roboflow Universe, https://universe.roboflow.com/robopick-8rdnw/robopick-new, licensed CC BY 4.0.

- Source: RoboPick new, version 1 (Roboflow Universe, workspace Robopick) (https://universe.roboflow.com/robopick-8rdnw/robopick-new/dataset/1)
- License: CC BY 4.0
- Changes made for this demo: 100 of the dataset's 236 images: all 35 valid and test images plus 65 evenly spaced train images, unchanged
  from the 640 x 640 Roboflow export. Files renamed f000_<capture time>.jpg and reordered. Classes renamed (Box to
  carton, Flyer to mailer) and labels converted to CVAT polygons. 15 of the valid and test images, with the
  dataset's own outlines, form the answer key. 10 of the 100 images are copied, without labels, into an empty
  "run the model" task.

- A top-down color camera over a dense pile of touching polybags, paper mailers and a few cartons in a pick cell. It is a bulk pile, not a pallet, and these are public images, not yours.
- Two labels, both polygons: carton, and mailer for plastic polybags and paper mailers together. The dataset has one class for both and no envelope class, so the demo cannot tell polybags from envelopes.
- Cartons are the minority: 37 carton and 138 mailer outlines on the 15 answer-key images.
- Roboflow stretched the camera frames to 640 x 640, so items look slightly squashed.
- All images come from one cell over two days (Jun 28 to 29, 2024), so many images look alike.
- The answer-key outlines are the dataset author's, not checked image by image; items cut by the image edge are outlined only where visible.

## Model

- `model/parcel_seg_yolo11s.pt`: YOLO11s-seg by Ultralytics (https://github.com/ultralytics/ultralytics),
  AGPL-3.0, fine-tuned for this demo by the CVAT team on the 201 train images of RoboPick new v1
  (Robopick, Roboflow Universe, CC BY 4.0). Ultralytics itself (installed only if you run
  `scripts/auto_annotate.sh`) is also AGPL-3.0. That is fine for evaluating CVAT; review the AGPL
  terms, or use your own model, before building it into a product.
- `model/parcel_seg_func.py` is the CVAT function that runs it. It was trained on public images
  from one pick cell, not on your images.
- The first-pass outlines in the backup were made by this same model. In the live demo it was connected to CVAT Online as an agent function, which open-source CVAT does not include; scripts/auto_annotate.sh runs the same weights on your machine through cvat-cli instead. How it scores, and why those numbers flatter it, is in model/README.md.

## CVAT

CVAT is open source under the MIT License: https://github.com/cvat-ai/cvat. `scripts/setup.sh`
downloads it at tag `v2.82.0`. CVAT Online features shown in `clickthrough.html` are not part
of the open-source release.
