# Model Browser update, November 29, 2026

Draft announcement of the Model Browser update that follows the merge of
`develop` into `main` in `sima-neat/models`. The page keeps `noindex` and stays
out of the timeline in `../index.html` until it is published.

## Where the numbers come from

The numbers were read on November 29, 2026 from a customer view of the Model
Browser built from `sima-neat/models` `develop` at `1db46ae2`, reading the
`develop` catalog from the production Model Registry. Production shows `main`
until the merge, so read every number again from the
[Model Browser](https://developer.sima.ai/models/) after the merge and the
`main` promotions.

| On the page | Source |
| --- | --- |
| 3 new filters | the Platform, Neat Core and Compiler filters of the catalog |
| 6 faster YOLO nano models, +62% | the YOLO nano chart below |
| 6 speculative decoding models | the models of the Table view with MTP or DFlash in their name and a measured result |
| headline results | the Performance and Accuracy sections of each model page, for the variant named on the tile |
| YOLO nano chart, November 29 | the Table view, W8A8 |
| YOLO nano chart, November 17 | the Nov 17 announcement for the three detectors, and the `main` catalog's performance results for the three OBB models |
| speculative decoding chart | each model's GSM8K workload in its performance result; the Table view shows the range across prompt sets |
| Platform 3.0.1, Neat Core 0.6.2, Model Compiler 3.0.1.0 | the Platform, Neat Core and Compiler filters |
| DevKit 1 GHz, 1.4 GHz, 16 GB | the DevKit card in Performance details |

## Screenshots

`assets/catalog-1440.jpg` and `assets/catalog-2400.jpg` show the catalog with
the new filters, captured at 1440 pixels wide from the customer view above
with the staging banner removed. Retake them from production after the merge.

`assets/hero-illustration.png` is the illustration of the November 17 page.

The page covers only what changed since the November 17 announcement, and links
to it for the catalog tour, reproduction and getting started.

## Before publishing

- Read every number again from production, and retake the screenshots.
- Replace `assets/hero-illustration.png` with the original illustration, as
  for the November 17 page.
- Remove `<meta name="robots" content="noindex">` and add the page to the
  timeline in `../index.html`.
