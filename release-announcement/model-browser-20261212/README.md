# Model Browser release, December 12, 2026

Announcement of the Model Browser release that follows the merge of `develop`
into `main` in `sima-neat/models`. The timeline in `../index.html` lists it as
the latest announcement. Like the earlier Model Browser pages, it keeps
`noindex`.

## Where the numbers come from

The numbers were read on December 12 and 13, 2026 from a customer view of the
Model Browser built from `sima-neat/models` `develop`, reading the `develop`
catalog from the production Model Registry. Production shows `main` until the
merge, so read every number again from the
[Model Browser](https://developer.sima.ai/models/) after the merge.

| On the page | Source |
| --- | --- |
| 153 models, 52 model families, 284 variants, 17 tasks | the catalog's Table view, Cards view and Task filter; variants are the precisions the Table view lists, each model counted once |
| (+13) models, (+5) families, (+26) variants | the same counts on the production Model Browser on December 12: 140 models, 47 families, 258 variants, 17 tasks |
| Speech table: WER, CER, RTFx, pipeline latency, SoC power | each W8A16 model page, Performance and Accuracy sections |
| Speech table: FP32 WER and CER | [Model Browser FP32 baselines](https://developer.sima.ai/models/reference-metrics.dfdf8d1cbd9b.json) for English FLEURS, read December 14, 2026; Whisper FP32 updated to OpenAI standard decoding in `sima-neat/models` #1640 |
| Whisper has its first results | the production Model Browser on December 12 shows the three Whisper models as not measured |
| Parakeet and Fluid Speech Pro: 25 European languages, new text every 2 seconds from a 14-second window | each model's README in `sima-neat/models` |
| Accelerator section: YOLOv8n-seg W8A8 pipeline throughput 1,310.3 inferences/s, accelerator-only throughput 1,335.1 inferences/s, accelerator-only latency 0.75 ms | the model page's Performance details; mean of 200 runs from `sima-neat/models` #1543; the old names Throughput and Average latency from #1610 |
| Accelerator animation labels | the MLA carries accelerator-only latency, which is the same whether frames overlap, because the MLA runs one frame at a time; the whole pipeline carries pipeline throughput, because pipeline latency is measured one frame at a time |
| Vision rows, accelerator-only throughput: YOLOv8n-seg 1,335.1, SuperPoint Open 599.2 and DINO ResNet-50 606.4 inferences/s; LightGlue (SiMa) 164.7 image pairs/s | each W8A8 or W16A16 model page's Performance details |
| Vision rows, accuracy: YOLOv8n-seg 29.85% and YOLOv8x-seg 42.25% mask mAP, SuperPoint Open 62.09% repeatability, LightGlue (SiMa) 14.71% pose AUC at 5°, DINO ResNet-50 79.94% k-NN top-1 | each model page's Accuracy section |
| SuperPoint Open and LightGlue (SiMa) shown as one pair, fine-tuned on drone views | `models/lightglue_sima/model.yaml` and its README in `sima-neat/models`: LightGlue (SiMa) is fine-tuned for SuperPoint Open's keypoints and descriptors, and its package holds the matcher only |

The hero and model illustrations are inline SVG in `index.html`, drawn for this
page.

## Before publishing

- Read every number again from production after the merge.
