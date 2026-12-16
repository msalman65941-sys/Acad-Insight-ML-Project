# PFAI — AcadInsight team responsibilities

**Course:** Programming for Artificial Intelligence (PFAI)  
**Program:** BS AI, Semester 3, AI/3-1, Riphah International University  
**Instructor:** Musharraf  
**Main repository:** [Muhammad Salman — Acad-Insight-ML-Project](https://github.com/msalman65941-sys/Acad-Insight-ML-Project)

## Layer-wise ownership plan

These assignments are for maintenance, review and future work on the integrated submission. The existing code was uploaded as a combined project; Git history alone does not establish which student originally authored each file. Each student must confirm their own historical work separately.

| Member | SAP | Assigned layer | Branch |
|---|---|---|---|
| Muhammad Salman (repository owner) | 72373 | Layer1 — Frontend | `salman/layer1-frontend` |
| Shan | 72387 | Layer2 — Data and ML artifacts | `shan/layer2-data-ml` |
| Shaheryar Khan | 72775 | Layer3 — Python backend and integration | `shaheryar/layer3-backend` |

### Layer1 — Muhammad Salman
- HTML template, CSS layout, JavaScript navigation, forms, charts and user interaction.
- Verify frontend routes, readable charts, prediction inputs and API integration.
- Paths: `Layer1/templates/` and `Layer1/static/`.

### Layer2 — Shan
- Raw and cleaned datasets, trained model files, prediction exports, figures, and evaluation results.
- Review data quality, model outputs and metrics; coordinate changes to training with Layer3.
- Paths: `Layer2/dataset/`, `models/`, `predictions/`, `figures/`, `results/` and local database storage.

### Layer3 — Shaheryar Khan
- Python application and API, configuration, preprocessing, model training, inference, academic calculations, SQLite CRUD, notebook and tests.
- Coordinate preprocessing and ML model compatibility with Layer2; review application startup and integration.
- Paths: `Layer3/`.

## Collaboration workflow

1. Salman manages the main repository and grants the other members write access as collaborators.
2. Each member works on their named branch, tests real changes, and commits those changes under their own GitHub account.
3. Submit a pull request into main; review and merge after checking the integrated application.
4. Keep `main` as the working integrated version. Do not fabricate past commits or assign historical authorship based solely on branch names.

## Deployment and verification

The repository includes a local Python web application. Install dependencies from `requirements.txt` and run `python Layer3/app.py` from the root, then open http://127.0.0.1:5000. The existing Streamlit entry file is empty; a successful public deployment has not been independently verified. Repository hosting and application deployment are different. No deployment configuration or existing program files were changed in this documentation update.

See [README](../README.md) and [recorded build results](../TEST_RESULTS.md).
