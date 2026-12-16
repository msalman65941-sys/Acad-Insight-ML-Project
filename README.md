# AcadInsight

### Smart Student Performance Prediction & Academic Analytics System

**Programming for Artificial Intelligence (PFAI) — Final Semester Project**  
Riphah International University · Faculty of Computing · BS Artificial Intelligence · Semester 3 · AI/3-1 · Fall 2026

[![Live Demo](https://img.shields.io/badge/Live_Demo-Vercel-000000?logo=vercel&logoColor=white)](https://acad-insight-ml-project-4y45.vercel.app/)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Backend-Flask-000000?logo=flask)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.8.0-F7931E?logo=scikitlearn&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)
![Accuracy](https://img.shields.io/badge/Test_Accuracy-86.07%25-16866B)

**[Open the AcadInsight web application](https://acad-insight-ml-project-4y45.vercel.app/)** · [ML evaluation results](TEST_RESULTS.md) · [Research notebook](Layer3/AcadInsight.ipynb)

---

## 01 · Project overview

AcadInsight is a machine learning-powered web application designed to estimate student exam performance, analyze academic records and support informed study planning. It combines supervised and unsupervised learning with academic management tools in a single browser-based interface.

The project demonstrates the complete PFAI workflow: data preparation, exploratory data analysis (EDA), model training and evaluation, model selection, saved-pipeline inference, frontend/backend integration and cloud deployment configuration.

### Key capabilities

- Predict a numerical exam score and a performance category using trained models.
- Explore alternative study scenarios through a What-If Simulator.
- Group similar learning profiles using K-Means clustering.
- Manage student records, subjects, assessments and attendance.
- Calculate credit-weighted GPA and CGPA independently of ML predictions.
- Visualize dataset statistics, model results and prediction history.
- Generate rule-based study recommendations and export CSV reports.

## 02 · Team and layer ownership

**Submitted to:** Musharraf  
**Course:** Programming for Artificial Intelligence (PFAI)

| Team member | SAP ID | Assigned layer | Responsibility | GitHub |
| :--- | :---: | :--- | :--- | :--- |
| **Muhammad Salman** | 72373 | **Layer1 — Frontend** | User interface, dashboard, navigation, forms, charts and frontend integration | [@msalman65941-sys](https://github.com/msalman65941-sys) |
| **Shan** | 72387 | **Layer2 — Data & ML assets** | Dataset organization, saved models, prediction exports, figures and evaluation artifacts | [@ShanShahidAI](https://github.com/ShanShahidAI) |
| **Shaheryar Khan** | 72775 | **Layer3 — Source code** | Python backend, preprocessing, ML training, inference, academic calculations and API integration | [@Vincenzo-ai-sys](https://github.com/Vincenzo-ai-sys) |

Layer ownership is recorded as reported by the team for its project presentation and ongoing maintenance; this is not an independently audited history of individual code authorship. Muhammad Salman is the repository owner and integration lead. The three layers operate together as one application.

[Team responsibilities and collaboration notes](Documentations/PFAI_TEAM_RESPONSIBILITIES.md)

## 03 · System architecture

```mermaid
flowchart LR
    U[Student / User] <--> L1["Layer1 · Frontend<br/>HTML · CSS · JavaScript"]
    L1 <-->|HTTP / JSON| L3["Layer3 · Python backend<br/>Flask · ML inference · Analytics"]
    L3 <-->|Load models / read and write| L2["Layer2 · Data and ML assets<br/>CSV · Joblib · Figures · SQLite"]
    V["Vercel · root app.py"] --> L3
```

The frontend communicates with Python through HTTP requests. The backend validates input, loads fitted ML pipelines and returns results as JSON. The original frontend is served by the Flask application; Vercel uses the root-level Flask adapter rather than a rewritten Streamlit interface.

### Repository structure

```text
Acad-Insight-ML-Project/
├── Layer1/                      # Presentation layer
│   ├── templates/              # Shared HTML shell
│   └── static/                 # CSS, JavaScript and assets
├── Layer2/                      # Data and ML artifacts
│   ├── dataset/                # Original and cleaned CSV
│   ├── models/                 # Three selected fitted pipelines
│   ├── predictions/            # Prediction exports
│   ├── figures/                # EDA and evaluation plots
│   ├── results/                # Model comparison and metadata
│   └── database/               # Local SQLite data
├── Layer3/                      # Application and research code
│   ├── AcadInsight.ipynb
│   ├── app.py                  # Local application entry point
│   ├── config.py
│   ├── preprocessing.py
│   ├── train.py
│   ├── prediction.py
│   ├── analytics.py
│   ├── database.py
│   └── tests/
├── Documentations/              # Project collaboration documentation
├── app.py                       # Vercel Flask entry point
├── .python-version              # Python 3.12 for deployment
├── requirements.txt
├── TEST_RESULTS.md
└── README.md
```

Core structure shown; ancillary files may also be present.

## 04 · Application modules

| Academic management | Machine learning | Analytics and reporting |
| --- | --- | --- |
| Overview Dashboard | AI Performance Predictor | Dataset Explorer |
| Student Management | What-If Simulator | ML Model Lab |
| Academic Management | Student Clustering | Reports & History |
| GPA / CGPA Calculator | Smart Recommendations | |
| Attendance Analyzer | | |

The twelve views share a common interface. GPA, CGPA and attendance use entered academic records, while score/category predictions use the trained models. Recommendations are rule-based.

## 05 · Dataset and preprocessing

**Dataset:** [Student Performance Factors — Kaggle](https://www.kaggle.com/datasets/lainguyn123/student-performance-factors)

| Dataset statistic | Value |
| --- | ---: |
| Original records | 6,607 |
| Cleaned records | 6,606 |
| Original columns | 20 |
| Missing cells (raw dataset) | 235 |
| Exact duplicate rows | 0 |
| Selected input features | 10 |
| Training / validation / test | 4,624 / 991 / 991 |

Six numerical inputs: study hours, attendance, previous scores, sleep hours, tutoring sessions and physical activity.

Four categorical inputs: motivation level, access to resources, parental involvement and teacher quality.

The regression target is `Exam_Score`. Classification uses project-defined score bands: **Needs support** (below 65), **Developing** (65–69), and **Strong** (70 or above). These are not official university grades.

```mermaid
flowchart LR
    A[Raw CSV] --> B[Clean and define targets]
    B --> C[Stratified 70/15/15 split]
    C --> D[Fit preprocessing on training data]
    D --> E[Train candidates]
    E --> F[Select using validation metrics]
    F --> G[Evaluate on held-out test]
    G --> H[Save winning pipelines]
```

One invalid exam score of 101 was excluded. Numerical missing values are handled by median imputation; categorical missing values by most-frequent imputation. Standard scaling and one-hot encoding are applied within fitted pipelines. The exam score is excluded from prediction inputs to prevent target leakage. Random seed: 42.

## 06 · Machine learning results

### Classification — performance category

| Model | Validation accuracy | Validation macro F1 |
| --- | ---: | ---: |
| **Logistic Regression (selected)** | **84.16%** | **84.03%** |
| Random Forest | 81.23% | 80.94% |
| Decision Tree | 69.93% | 70.38% |

**Held-out test:** Accuracy **86.07%**, macro F1 **85.89%**, macro precision **84.49%**, macro recall **87.89%**. Macro F1 is used for selection because each category deserves equal weight despite class imbalance.

### Regression — numerical exam score

| Model | Validation RMSE | Validation MAE |
| --- | ---: | ---: |
| **Linear Regression (selected)** | **2.5484** | **0.9726** |
| Random Forest | 2.6675 | 1.2032 |
| Decision Tree | 2.9409 | 1.6434 |

**Held-out test:** MAE **0.8891 marks**, RMSE **2.1830 marks**, R² **0.6775**. Lower validation RMSE determines the winner; R² measures explained variance, not classification accuracy.

### Unsupervised learning — K-Means

K values 2–5 were compared using six numerical features without target labels. **K=2** achieved the highest validation silhouette (0.1238); held-out silhouette was **0.1201**. The two clusters contain 3,322 and 3,284 cleaned records. Weak separation means clusters are exploratory profiles, not fixed academic-risk labels.

All results above come from the saved project evaluation artifacts. [Detailed model metadata](Layer2/results/model_info.json) · [Test report](TEST_RESULTS.md)

## 07 · Technology stack

| Area | Technologies |
| --- | --- |
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask, REST-style JSON endpoints |
| Machine learning | Scikit-learn 1.8.0, Joblib |
| Data processing | Pandas, NumPy, SciPy |
| Visualization | Matplotlib, browser charts |
| Local storage | SQLite |
| Research | Jupyter Notebook, VS Code |
| Version control & hosting | GitHub, Vercel |

## 08 · Run locally in VS Code

Use Python 3.12 or another compatible version (the original training environment used 3.13). Open the repository root in VS Code and select your Python interpreter.

```powershell
git clone https://github.com/msalman65941-sys/Acad-Insight-ML-Project.git
cd Acad-Insight-ML-Project
python -m pip install -r requirements.txt
python Layer3/app.py
```

Open **http://127.0.0.1:5000** in your browser. Alternatively, run `Layer3/app.py` using the VS Code Python extension. Stop the server with Ctrl+C.

The included fitted models load at startup. No retraining is required for normal use. Keep the pinned scikit-learn version to match the saved models.

### Research notebook and retraining

Open [AcadInsight.ipynb](Layer3/AcadInsight.ipynb) using the Jupyter extension. The notebook presents the saved experiments and outputs. Set `RETRAIN = True` in its training cell to recreate the experiments, or run:

```powershell
python Layer3/train.py
python -m unittest discover -s Layer3/tests -v
```

Restart the application after retraining. Load only trusted Joblib artifacts.

## 09 · Cloud deployment — Vercel

**Project demo URL:** [acad-insight-ml-project-4y45.vercel.app](https://acad-insight-ml-project-4y45.vercel.app/)

The repository includes a root-level Flask entry point for Vercel and a Python version file. It reuses Layer1, Layer2 and Layer3, preserving the original web interface.

| Deployment setting | Value |
| --- | --- |
| Platform | Vercel |
| Git repository | `msalman65941-sys/Acad-Insight-ML-Project` |
| Branch | `main` |
| Application preset | Flask |
| Root directory | `./` |
| Entry point | `app.py` (root) |
| Python version | 3.12 (`.python-version`) |
| Dependencies | `requirements.txt` |
| Build/output settings | Framework defaults |

To reproduce the deployment, import this repository into Vercel, select the Flask preset and root directory, then deploy. The root adapter exports the Flask `app` object, routes requests to the existing backend and caches the fitted predictor within each warm function instance.

```mermaid
flowchart LR
    A[VS Code] -->|Commit and push| B[GitHub main]
    B --> C[Vercel build]
    C --> D[Flask serverless app]
    D --> E[Original AcadInsight website]
```

The demo URL was supplied by the project team. The current hosted response and all cloud modules have not been independently verified during this README update.

> [!IMPORTANT]
> Vercel uses temporary SQLite storage at `/tmp/acadinsight.db`. Data may disappear or differ across function instances and deployments. Use fictional student records only. Persistent multi-user storage and authentication are not implemented.

## 10 · Testing and demonstration

The original build report records **8/8 passing automated tests**, an executed notebook, JavaScript syntax checks and successful local HTTP checks for all twelve pages. These are historical local test results, not a new cloud acceptance-test result.

Suggested demonstration:

1. Open the dashboard and review the Dataset Explorer and ML Model Lab.
2. Submit inputs in the AI Predictor; the recorded default example is **66.77 / 100 — Developing**.
3. Compare study scenarios in the What-If Simulator.
4. Add a fictional student, record assessment weights and attendance, then calculate GPA/CGPA.
5. Review clustering profiles, recommendations and export prediction history.

[Read the original verification report](TEST_RESULTS.md).

## 11 · Limitations and future improvements

- Dataset provenance and generalization to actual university students are not independently verified.
- Classification probabilities are estimates; score and category models can disagree.
- What-if estimates do not establish causation. Clustering separation is weak.
- GPA uses an illustrative grading policy rather than verified official Riphah rules.
- No authentication or production-grade data security; cloud SQLite is temporary.
- Future work: persistent cloud database, access controls, real institutional data validation and complete cloud/browser acceptance testing.

## 12 · Academic purpose

AcadInsight is an educational prototype developed for the **Programming for Artificial Intelligence (PFAI)** course at **Riphah International University**. It demonstrates applied machine learning, data analytics and full-stack application integration rather than a production student assessment system.

**Muhammad Salman · Shan · Shaheryar Khan**

BS Artificial Intelligence | Semester 3 | Fall 2026
