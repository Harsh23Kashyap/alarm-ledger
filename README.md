# Alarm Ledger

A review desk for a calibration tradeoff in robot failure monitoring. Inspect actual saved score paths, compare two thresholds, replay samples and export an episode review. Notes stay in the browser.

[Website](https://harsh23kashyap.github.io/alarm-ledger/) · [Sentinel paper](https://arxiv.org/abs/2410.04640v2) · [Original code](https://github.com/agiachris/sentinel)

## Finding

At the prespecified 10% nominal setting, the finite-rank rule removes **three false alarms and three correct warnings** relative to the released empirical quantile. It detects 6 of 10 failures, versus 9 of 10 for the released rule. This is a tradeoff, not an overall improvement. At 5%, the standard corrected rank exceeds the ten calibration examples and yields an infinite threshold, producing no alarms.

The original 5% STAC counts are reproduced from released cached evidence: 8 true positives, 1 false positive, 2 false negatives and 9 true negatives. These are the original robot study's saved scores. This project performs no new robot trials, policy training or vision-language inference.

All 20 test episodes and 10 successful calibration episodes are retained. The ordinary maximum-calibration quantile control exactly ties the released function; maximum and terminal scores coincide on all 30 paths. Joint STAC/VLM calibration remains unrun because the released result object lacks VLM calibration predictions. The corrected rank is ordinary split conformal, explicitly described in Appendix D; no new theorem or detection algorithm is claimed.

## Evidence

- `PROTOCOL.md`, `SOURCE_REVIEW_AMENDMENT.md`, `FREEZE.json`: prospective choices and pre-outcome source clarification. Preparation was committed privately at cb2f5b9 before the first numerical audit; curated public history starts separately.
- `input.json`: numerical projection from the complete official Push Chair archive census. No images, model response text, raw archive or private contact records are bundled.
- `results/first-results.json`: original 12 arm/risk combinations and 240 episode decisions.
- `validate_study.py`: independent scalar interpolation/rank/infinity, first-alarm/time and confusion-count reconstruction.
- `check_fixtures.py`: 297 exact exchangeable-rank bounds plus tie, infinity and early-maximum fixtures.
- `SCIENCE_SEAL.json`: 16 scientific files, kept byte-identical.
- `FINDINGS.md`: original research-stage findings. Its final paragraph records that the site was pending at that stage; the live desk is linked above.

The nominal conformal percentage depends on exchangeability and is marginal over calibration data. This tiny, shifted, single-task test census does not establish OOD false-alarm control or safe robot deployment. The application exposes the sensitivity lost when alarms disappear.

## Run locally

Saved-result checks and the static build use standard Python and Node:

```sh
python3 validate_study.py
python3 check_fixtures.py
python3 validate_published.py
python3 scripts/build_site.py
python3 -m http.server 8000 --directory _site
```

The Pages workflow runs these checks before publishing the explicitly allowlisted runtime. It does not call a model or redownload the archive.

## Re-extract the input

The [official download script](https://github.com/agiachris/sentinel/blob/6dc89ca4cb30f75ce834811c2d1b31f7ffadf7b5/scripts/download/download_datasets.sh) links `push_chair_datasets.zip`, Drive ID `1UW2lxqQiu90NTDsPmqxx8wVZ7aSlp504`, 269,809,141 bytes. Obtain that file from the authors, install NumPy and pandas in an isolated environment, then run:

```sh
python3 reproduce_projection.py /path/to/push_chair_datasets.zip
```

The wrapper checks the archive SHA256, recreates the frozen acquisition layout in a temporary directory, restricts pickle deserialization to explicit NumPy/pandas data constructors, and compares the new projection byte for byte. It does not overwrite first results. The tested fresh projection SHA is `ddb839ff78f7cc36fada87b9ce750dfed63416e332f6631671ccea75faa4f429`.

To rerun the numerical study, use a separate copy with an empty `results/` directory, NumPy installed, and `python3 run_study.py`. The runner refuses to overwrite `first-results.json`. Retain the original evidence separately; do not tune parameters against the saved test labels.

## Application checks and limits

Native browser checks exercised 20 episodes × 3 settings and 402 sample-table rows. Displayed source IDs, paired warnings and values matched an independent reconstruction. Save/reload/clear/undo, three actual exports with escaped HTML, finite playback, protected presentation editing, keyboard skip/focus, 390px at 200% text, 820px dark theme and actual 404/checksum Retry recovery were checked. Twelve specified text/palette pairs passed 4.5:1.

The first text-checksum comparison failed because the browser transport sorted object keys; canonical field arrays then matched all values. The first failure is retained privately. No spoken screen-reader audit, OS reduced-motion emulation, exhaustive SVG contrast, native drag/print or multi-browser pass is claimed.

## Attribution

Christopher Agia, Rohan Sinha, Jingyun Yang, Zi-ang Cao, Rika Antonova, Marco Pavone and Jeannette Bohg, *Unpacking Failure Modes of Generative Policies: Runtime Monitoring of Consistency and Progress*, CoRL 2024, arXiv 2410.04640v2. The unchanged detector function is from pinned commit `6dc89ca4cb30f75ce834811c2d1b31f7ffadf7b5`; its MIT notice is retained in `source/LICENSE`.

Numerical facts derive from the authors' released Push Chair archive SHA `8bbc3a62a98cbdd9f810d5c1f897ffb4f29cffb2985bf52fa8fb626bb34476f1`. The original 319GB collection, robot media, checkpoints and PDFs are not redistributed. Fonts retain their licenses and provenance in `site/fonts/`.

Independent research and implementation by Harsh Kashyap; no affiliation or endorsement implied. Faculty contact restrictions remain applicable; publication is not outreach.
