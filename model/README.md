# The demo model

`parcel_seg_func.py` is a CVAT auto-annotation function. It outlines each carton and mailer as a
polygon, using `parcel_seg_yolo11s.pt` (YOLO11s-seg by Ultralytics, fine-tuned for this demo).
`bash scripts/auto_annotate.sh` runs it on your machine with `cvat-cli` and uploads the outlines.
This works on open-source CVAT (free).

The first-pass outlines already in the restored project came from this same model. In the live
demo it was connected to CVAT Online as an agent function, which open-source CVAT does not have;
here the script runs it locally instead, and the result is the same kind of outlines.

## How it was trained

- Base: YOLO11s-seg with its standard COCO weights (Ultralytics, AGPL-3.0).
- Data: the 201 train images of RoboPick new v1 (Robopick, Roboflow Universe, CC BY 4.0), with
  the dataset's classes Box and Flyer renamed carton and mailer.
- 80 epochs on CPU. The best epoch was chosen on 20 held-out images that are not in the answer
  key, so the model never saw the 15 answer-key images.

## How it scores

Measured by the CVAT demo team on Dec 10, 2026, on all 15 answer-key images of this project
(175 outlines: 37 carton, 138 mailer). Whole 640 px images, confidence 0.4, an outline counts as
found when its mask overlaps the answer key's by IoU 0.5 or more with the same label.

| | Found | Missed | Extra | Precision | Recall |
|---|---|---|---|---|---|
| All | 161 | 14 | 21 | - | 92.0% |
| Carton | 35 | 2 | 2 | 94.6% | 94.6% |
| Mailer | 126 | 12 | 19 | 86.9% | 91.3% |

Shape accuracy over all outlines: 82.1%. 6 of the 15 images have no misses.

What it gets wrong:
- Of the 14 misses, 5 have nothing drawn on them, 4 mailers sit inside or under a neighbour's
  outline (merged or hidden in a dense pile), 3 mailers get a loose outline, and 2 get the wrong
  label.
- Of the 21 extras, 11 are drawn where the answer key has no item (not checked image by image;
  some may be items the answer key left out), 5 are carton and mailer swaps, 4 are loose outlines
  of real mailers and 1 mailer outline spans two items.
- At confidence 0.25 it found 163, missed 12 and drew 34 extras, so 0.4 is the default.

Against the demo's proposed quality rules, recall (92.0% overall, 91.3% for mailers) is below the
0.95 "Every item found" bar, and mailer precision (86.9%) is below the 0.9 "No phantom items" bar.
`bash scripts/quality_report.sh` shows those gaps per job.

**Read these numbers with care.** The training images and the answer key come from the same pick
cell over two days, so the model will score lower on your cells. 65 of the 100 images in the main
batch, and 6 of the 10 in the "run the model" batch, were in its training data, so its outlines
on those look better than they would on new images. It was not tested on any of your images.

## Use your own model

- An Ultralytics segmentation model whose labels are carton and mailer:
  `WEIGHTS=/path/to/your_model.pt bash scripts/auto_annotate.sh`
- Anything else: edit `__init__` and `detect` in `parcel_seg_func.py`. Return polygons whose label
  ids match `spec`, and keep the label names the same as the CVAT project's.

## License

Ultralytics and the YOLO11 weights are AGPL-3.0. That is fine for evaluating CVAT. Review the AGPL
terms, or use your own model, before building it into a product. The fine-tuning data is
RoboPick new v1 by Robopick (CC BY 4.0). Full credits are in `LICENSES.md`.
