# Walkthrough: AWL Automation demo on open-source CVAT

A self-guided tour of the same flow you saw in the demo, on your own machine. Open `clickthrough.html` next to this file to see each screen as it looked in CVAT Online.

Each step is marked **Free** (works in open-source CVAT) or **CVAT Online** (a paid feature, shown in the click-through only). Run `bash start.sh` first (or `bash scripts/setup.sh` and `bash scripts/restore.sh`); the links below are printed by `restore.sh` and saved in `demo/local-urls.txt`.

## a. Connects to your architecture

1. **Attach cloud storage** (Free). Every pick cell produces images, and they stay where you keep them today. CVAT connects to your own bucket on AWS, Azure or Google Cloud and reads the images in place, so nothing is copied into a new system before labeling starts.
   - Try it: open Cloud Storages in the top bar and click the plus button to see the form.
2. **Projects** (Free). Each use case gets its own project. Robot pick vision is one; if you later label something else, a new product mix or a new cell, that can be its own project with its own labels and rules.
3. **AWL Automation project** (Free). Everything for robot pick vision lives here: the labels, the cell images and the quality rules. Images and labels go in and out from the Actions menu, so CVAT sits between your cameras and your training, without changing either.
   - Try it: open the `project` link from `demo/local-urls.txt`.
4. **Project actions** (Free). Import brings in outlines you already have, from earlier sites or a supplier, so that work is not lost. Export sends checked outlines out to whoever trains your pick model.
5. **Export formats** (Free). These are standard formats, such as COCO polygons and YOLO segmentation, so the training code for your pick model reads the export directly, with no conversion step. Your engineers can do the same from the API, the Python SDK or the command line.
   - Try it: Actions, Export dataset, then open the format list.

## b. Project setup

6. **Labels set once** (Free). Here is pick perception written as labels: carton and mailer, one outline per item. A robot needs to know where one item ends and the next begins, so each item gets its own outline even when it touches its neighbour. A new item type for a new site is one more label here.
7. **Label details** (Free). Each label can carry extra detail. Carton has none yet. If your robots need more per item, such as pickable, occluded or damaged, adding it later is one edit.
   - Try it: click the pencil on the carton label, look, then Cancel.
8. **The batches** (Free). Images come in as batches, called tasks, and each one inherits the labels we just saw. We'll start with a fresh batch that has no labels on it yet.

## c. Automatic annotation

9. **A fresh batch** (Free). The 10-image "run the model" task: cell images with nothing drawn on them yet. On a real project this is a new site or a new product mix, with hundreds of mixed items to outline before anyone can train on them.
   - Try it: open the `run_task` link from `demo/local-urls.txt`.
10. **Task actions** (Free). On the task page, Actions is where a model's first pass over the whole batch starts in CVAT Online. People then correct a draft instead of starting from a blank image. In this package you run the model with `bash scripts/auto_annotate.sh` instead (step 13).
11. **Choose a model** (CVAT Online). First we choose which model takes the first pass. Every model connected to the account is listed here: your own pick model, your vision supplier's, or one from Hugging Face or Roboflow.
   - On open source: not available. See this screen in `clickthrough.html`.
12. **Automatic annotation** (CVAT Online). Map what the model knows to your labels, carton to carton and mailer to mailer. Your own model plugs in the same way. One click on Annotate and every image in the batch gets a first pass of outlines, so your team starts from a draft instead of a blank image.
   - On open source: this dialog needs models deployed with Nuclio, a separate setup. The simpler route is `scripts/auto_annotate.sh`, which runs a model on your machine and uploads its outlines.
13. **Back to the project** (Free). In the demo we went back to the project while the model worked. Here you run the model yourself.
   - On open source: the 10-image "run the model" task is in the backup and starts empty. `bash scripts/auto_annotate.sh` runs the demo's model on it from your machine (free, through cvat-cli); then open the task to see the outlines.
14. **The main batch** (Free). The main batch: 100 cell images that already carry the model's first pass, plus the 15-image answer key.
   - Try it: open the `task` link from `demo/local-urls.txt`.
15. **The job the model labeled** (Free). 100 images split into jobs of 25, so several people can work at the same time. Let's open a job and see what the model did.
16. **Model pre-labels** (Free). Every carton and mailer in this pile already has a draft outline. The hard spots for a pick robot are the ones to look at: touching mailers, shiny plastic, items half under a neighbour. That is where the model falls short, and where people and the quality check come in.
   - Try it: open the `model_job` link. Press F and D to move between images.

## d. Human in the loop

17. **Filter by who made it** (Free). People fix what the model got wrong: two touching items merged into one outline, a mailer missed in a dense pile. A reviewer can show only what the model drew, or only what a person drew, and correct from there. Every outline keeps track of who made it.
   - Try it: in the job, click Filters, Add rule, pick Source.
18. **Back to the batch** (Free). Back on the task page, the question is who does the correcting: your own team, or CVAT's annotators (next step, CVAT Online).
19. **Add annotators** (CVAT Online). When a new site brings a pile of new images, Outsource Labeling sends the batch to CVAT's annotators. They work to the same labels and the same quality rules, and your own team can work in the same project and have the final say.
   - On open source: not included. CVAT's annotators are a CVAT Online service.

## e. Quality you can measure

20. **The answer key** (Free). A small set of images, 15 here, outlined carefully once. Every job is scored against it, whoever drew the outlines: a model, an annotator or your team. Label quality is measured, not assumed.
   - Try it: open the `answer_key` link.
21. **Back to the batch** (Free). Go back to the task page.
22. **Back to the project** (Free). In the demo we went back to the project to open a small "finish check" batch: ten images with the model's first pass, so the CVAT Online check answers in about a second.
   - On open source: the small "finish check" batch only serves the CVAT Online check, so it is not in the backup. Follow the next steps in `clickthrough.html`.
23. **The finish check batch** (Free). The finish check batch has the same labels and the same rules as the main batch.
   - On open source: not in the backup (see the step before).
24. **The model's job** (Free). It still has only the model's outlines in it. Let's pretend an annotator calls it done.
   - On open source: this is the "finish check" batch, which is not in the backup. Use any job in the main batch for the next two steps.
25. **Finish the job** (Free). The annotator clicks Finish the job.
   - Try it: in a main-batch job, open Menu, then Finish the job.
26. **Confirm finishing** (Free). Finishing hands the job over as completed work, so CVAT asks you to confirm.
   - Try it: confirm. On open source the job is marked completed with no check (next step).
27. **The job bounces** (CVAT Online). It checked the job against the answer key before accepting it, and the scores are below your bar: items were missed or merged. The job goes back to the annotator, not on to training. A missed item is a bad pick, and here it is caught before your model ever learns from it.
   - On open source: the job completes without the check. Run `scripts/quality_report.sh` afterwards to get the same scores.
28. **Back to the batch** (Free). Every job has a score, not just this one. Go back to the main batch to see them.
29. **Back to the project** (Free). Go back up to the project.
30. **The main batch** (Free). Open the main batch of 100 images.
31. **Quality control** (CVAT Online). In CVAT Online, Quality control on the task is where you check quality at any time.
   - On open source: not available. See this screen in `clickthrough.html`.
32. **A score for every job** (CVAT Online). Every job gets a score against the answer key. You see how far a model, or a person, is from your standard before those outlines reach your pick model. On your own cell images, this is the number a pilot measures.
   - On open source: run `scripts/quality_report.sh` for the same per-job scores in the terminal. The score screens in the browser are CVAT Online.
33. **Your quality rules** (CVAT Online). These rules are written for picking. Every item found, recall of at least 95 percent, because a missed or merged item is a bad pick. No phantom items, precision of at least 90 percent, so the robot never reaches for a shadow or a label. And outline accuracy of at least 80 percent, because a loose outline moves the pick point. You set these, and every job is held to them.
   - On open source: the rules are loaded from `demo/quality.json` by `scripts/restore.sh` and used by the report. The requirements screen itself is CVAT Online.
34. **Export for training** (Free). Once a batch passes, the checked outlines export in your training format. Your vision team, or your supplier, trains the pick model on them. CVAT does not train your model; it makes sure what you train on is right. If you later plug your own model in for the first pass, the answer key keeps checking every batch whichever model drew it.
   - Try it: on the task page: Actions, Export task dataset.

---

The photos are a public dataset, not your data: RoboPick new dataset (v1, 2024-07-08) by Robopick on Roboflow Universe, https://universe.roboflow.com/robopick-8rdnw/robopick-new, licensed CC BY 4.0. Details in `LICENSES.md`.

