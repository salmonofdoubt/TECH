# Time-series forecasting: from real-world systems to artificial intelligence

**D4B · AI for Business | Teaching edition 3.4**

**Acknowledgements:** This educational laboratory builds upon the GPU and time-series forecasting workshop delivered by Sanjay Chakraborty at Linköping University on 11 December 2026 as part of the Digital4Business MSc programme. His workshop materials, ERA5-pretrained Timer checkpoint and subsequent interpretation guide provided the foundation for this independently prepared CPU-compatible teaching resource.

A CPU-friendly re-enactment of the Linköping University workshop on supervised forecasting and transfer learning. The lesson starts with the underlying electricity, thermal, financial and meteorological systems, then develops the mathematics and implements the experiments. No CUDA/NVIDIA GPU is required.

## Start here

<!-- LAB_DOI -->
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25238354.svg)](https://doi.org/10.5281/zenodo.25238354)
<!-- END_LAB_DOI -->

<!-- COLAB_LINK_START -->
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/salmonofdoubt/TECH/blob/master/D4B-Time-Series-Lab/D4B_Linkoping_Teaching_Lab_v3_4.ipynb)
<!-- COLAB_LINK_END -->

Choose a CPU runtime and run from top to bottom. The two benchmark datasets are downloaded automatically. The complete publisher/local bundle includes the original Timer checkpoint. The public edition downloads that exact checkpoint automatically once the reserved Zenodo record is published with public file access. If it is unavailable, the notebook runs the supervised part and explicitly skips Timer; it does not fabricate pretrained weights.

### Local Jupyter

Extract the complete laboratory bundle. In Terminal, from the extracted directory:

```bash
python -m pip install -r requirements.txt
jupyter lab D4B_Linkoping_Teaching_Lab_v3_4.ipynb
```

Keep `checkpoint.pth` beside the notebook. The full local bundle recognises it automatically. Colab does not automatically mount the contents of a GitHub repository; therefore the published notebook downloads the checkpoint itself.

## What the lab covers

| Learning stage | Result |
|---|---|
| Domain background | Transformer windings, electrical power, heat balance, oil temperature, currency quotes and ERA5 reanalysis |
| Data literacy | Actual CSV schema, metadata boundaries, raw data plots, chronology and hashes |
| Mathematical foundations | Standardisation, windows, persistence, univariate/multivariate/quadratic Ridge, random forests, neurons, gradients and attention |
| AI training | Reduced iTransformer and matched attention-free token mixer; Timer zero-, few- and full-shot adaptation with matched random-initialisation controls |
| Evaluation | MSE, MAE, RMSE, seed variability, paired incremental gains, fit-time comparisons, matched horizons, OT-specific errors and direction agreement |

All benchmark metrics are generated on execution. Illustrative physics and random-walk examples are explicitly identified and never train the benchmark models. The default profile uses fewer training examples/epochs and head-only Timer fine-tuning (matched against a frozen random backbone with head training). The added benchmark suite increases run time; this is a reconstruction, not an exact numerical replication.

## Temporal-context extension

Version 3.4 adds training-only daily, weekly and seasonal diagnostics, 24/96/168/336/672-hour contexts, three calendar conditions, validation-selected test evaluation and weekly/previous-year reference forecasts. The CPU profile uses one seed and two epochs for this exploratory study. Set `RUN_CONTEXT_STUDY=False` for the original shorter run, or `RUN_EXCHANGE_CONTEXT=True` for the optional financial history-only extension. The benchmark training split is only 360 days; annual repeatability is not established.

## For the repository publisher only

1. Confirm that the checkpoint redistribution permission covers public archival hosting on Zenodo. Retain the permission record; the upstream MIT code licence does not automatically licence the trained weights.
2. Create a Zenodo software deposit, reserve its version-specific DOI, and save the draft. Upload the unchanged `checkpoint.pth` (61,103,093 bytes) as a separate public file, not just inside an archive.
3. Extract this source package into `TECH/D4B-Time-Series-Lab/`. From that directory, configure the reserved DOI and the existing GitHub repository's default branch:

```bash
python3 configure_publication.py salmonofdoubt/TECH --branch master --subdir D4B-Time-Series-Lab --zenodo-doi 10.5281/zenodo.25238354
```

This edition is already configured for the reserved DOI and the TECH default branch (`master`). The script sets the version-specific Zenodo checkpoint URL, DOI links and nested Colab badge. It does not publish to either platform. The reserved DOI and file URL become live only after Zenodo publication.
4. Upload the configured notebook, README, provenance, licences, requirements and configuration script to the same Zenodo draft, alongside the separate checkpoint. Publish with appropriate file-level licence information and public file access.
5. Commit only the laboratory source files to the existing TECH repository and push. The checkpoint remains on Zenodo; the local `.gitignore` prevents accidental Git inclusion. Open the public notebook in a clean Colab CPU runtime and test the download checksum and full real-data run before circulating the link.

## Sources and acknowledgements

Based on the workshop and follow-up guidance by Sanjay Chakraborty (Linköping University, December 2026). Scientific references and upstream MIT software notices are included in the notebook and `UPSTREAM_LICENSES.txt`.

- [Electricity Transformer Dataset](https://github.com/zhouhaoyi/ETDataset)
- [Original exchange-rate data collection](https://github.com/laiguokun/multivariate-time-series-data)
- [THUML benchmark CSVs](https://huggingface.co/datasets/thuml/Time-Series-Library)
- [Time-Series-Library](https://github.com/thuml/Time-Series-Library) and [OpenLTM](https://github.com/thuml/OpenLTM)
- [ECMWF climate reanalysis](https://www.ecmwf.int/en/research/climate-reanalysis)

## Verification

The expanded computational workflow has been software-tested in a reduced CPU configuration using temporary synthetic fixtures for the benchmark tables and the actual workshop Timer checkpoint. No fixture data, fixture results or fabricated benchmark scores are distributed. A real benchmark run requires network access to the official CSVs (or locally cached copies). The configured Zenodo file URL must be tested after publication.
