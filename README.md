<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-lab-mobile.svg">
  <img src="assets/hero-lab.svg" width="100%" alt="Brij Patel — AI Engineering, Machine Learning and LLM Systems">
</picture>

<p align="center">
  <a href="https://brij-ptl.github.io/brij-ptl/"><strong>Interactive 3D Portfolio</strong></a> &nbsp;·&nbsp;
  <a href="https://github.com/brij-ptl">GitHub</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/brij-patel-6478b732a">LinkedIn</a> &nbsp;·&nbsp;
  <a href="https://leetcode.com/u/brijptl/">LeetCode</a> &nbsp;·&nbsp;
  <a href="https://www.codechef.com/users/brijptl/">CodeChef</a> &nbsp;·&nbsp;
  <a href="mailto:brijpatel.270@gmail.com">Email</a>
</p>

<img src="assets/divider-lab.svg" width="100%" alt="">

### `01 //` ENGINEERING OVERVIEW

I engineer practical AI and machine learning systems — moving from data preprocessing and model evaluation to FastAPI inference services, relational storage, and web interfaces. My core focus is grounded in machine learning fundamentals, model explainability, and clean service boundaries, while advancing into deep learning, transformers, LLM applications, and agentic AI architectures.

I treat a metric as meaningless until the data provenance, split strategy, and failure modes are clear.

<img src="assets/divider-lab.svg" width="100%" alt="">

### `02 //` TECHNICAL CAPABILITIES

| Domain | Stack & Focus |
| :--- | :--- |
| **Programming** | `Python` &nbsp; `C++` &nbsp; `SQL` &nbsp; `TypeScript` |
| **Data & Numerical Computing** | `NumPy` &nbsp; `Pandas` |
| **Machine Learning** | `Scikit-learn` &nbsp; `XGBoost` &nbsp; `SHAP` |
| **Visualization** | `Matplotlib` &nbsp; `Seaborn` |
| **Backend & Data Infrastructure** | `FastAPI` &nbsp; `SQLAlchemy` &nbsp; `PostgreSQL` |
| **Development Tools** | `Git` &nbsp; `GitHub` &nbsp; `Docker` &nbsp; `Jupyter Notebook` |
| **Current Research & Engineering** | `Deep Learning` &nbsp; `NLP` &nbsp; `Transformers` &nbsp; `LLM Applications` &nbsp; `Agentic AI` |

<img src="assets/divider-lab.svg" width="100%" alt="">

### `03 //` SELECTED ENGINEERING PROJECTS

#### 01. [Nidaan+](https://github.com/brij-ptl/AI_MDP) &nbsp;·&nbsp; `TEAM PROJECT`
> Multi-disease healthcare risk-screening platform combining report OCR, tabular classifiers, and SHAP explainability.

<img src="assets/arch-nidaan.svg" width="100%" alt="Nidaan+ system flow: Next.js UI to FastAPI service, OCR and rule-based symptom checker, 16 scikit-learn modules, and SHAP explainability">

- **Problem:** Early-stage risk screening and structured interpretation of uploaded medical reports inside a single interface.
- **System:** FastAPI backend, scikit-learn models across 16 disease modules, report OCR pipeline, SHAP feature attributions, and a Next.js + TypeScript web app.
- **My contribution:** Admin panel features, rule-based symptom checker, dashboard, and prediction history screens.
- **Scope & constraints:** 3 modules use public datasets; 13 use synthetic demonstration data. Not clinically validated and not a diagnostic tool.

---

#### 02. [MediSphere](https://github.com/brij-ptl/MediSphere) &nbsp;·&nbsp; `IN DEVELOPMENT`
> Modular healthcare platform enforcing strict separation between ML code and core application services.

<img src="assets/arch-medisphere.svg" width="100%" alt="MediSphere architecture separating Next.js frontend, FastAPI core API, PostgreSQL database, and isolated AI models suite">

- **Problem:** Keeping application workflows (bookings, inventory, payments) decoupled from model training and inference artifacts.
- **System:** Next.js frontend, FastAPI core API, PostgreSQL 16 managed via SQLAlchemy, Docker setup, and an isolated `AI models/` suite.
- **Engineering focus:** Service architecture, booking flows, inventory state, and payment-related backend workflows.
- **Status:** Training pipeline is written; disease models have not yet been trained.

---

#### 03. [NudgiFi — Behaviour AI](https://github.com/brij-ptl/nudgifi-task1-ba-g1) &nbsp;·&nbsp; `ONGOING`
> Human activity recognition study from smartphone motion sensor streams (`WISDM` dataset).

- **Problem:** Evaluating how short a sensor window is sufficient to distinguish walking, sitting, and other motion activities on unseen subjects.
- **System & focus:** Sensor signal preprocessing, window-length comparison, tree-based classification models, and subject-disjoint evaluation (testing on unseen people).
- **Status:** Active group study. No accuracy, F1 score, or final results reported yet.

---

#### 04. [Medical Disease Prediction](https://github.com/brij-ptl/CodeAlpha_DiseasePredictionFromMedicalData) &nbsp;·&nbsp; `LEARNING BUILD`
> Classical ML classification service for breast cancer, diabetes, and heart disease on public datasets.

- **Problem:** Exposing trained tabular classifiers through structured prediction endpoints with clean input scaling and report generation.
- **System & verified models:** `backend/train_models.py` trains **SVM** (`sklearn` Breast Cancer dataset, 5 features), **Logistic Regression** (Pima Indians Diabetes, 5 features), and **Random Forest** (UCI Cleveland Heart Disease `id=45`, 5 features), each with `StandardScaler`.
- **Interface:** FastAPI backend (`predict.py`, `report_service.py`) paired with an HTML, CSS, and JavaScript frontend.
- **Constraints:** Learning implementation on public datasets; not intended for clinical diagnosis.

---

#### 05. [Credit Scoring — FinSphere](https://github.com/brij-ptl/CodeAlpha_CreditScoringModel) &nbsp;·&nbsp; `LEARNING BUILD`
> Multi-class (5-tier) credit-risk scoring application comparing linear, tree, and boosting classifiers.

<img src="assets/arch-credit.svg" width="100%" alt="FinSphere credit scoring pipeline: synthetic data, feature engineering, model selection, FastAPI with SQLite, and Next.js dashboard">

- **Problem:** Turning raw personal financial attributes into engineered risk ratios and a structured credit-tier prediction interface.
- **System:** `backend/train_model.py` generates **5,000 synthetic samples** (13 raw + 8 engineered features = 21 total), scales with `StandardScaler`, and evaluates **Logistic Regression**, **Decision Tree**, **Random Forest**, and **XGBoost** by weighted ROC-AUC to save `model.pkl`.
- **Application layer:** FastAPI API with SQLAlchemy and SQLite (`finsphere.db`), connected to a Next.js (TypeScript) dashboard with credit scoring and simulator views.
- **Constraints:** Trained on synthetically generated rule-labeled data — not real credit-bureau defaults.

<img src="assets/divider-lab.svg" width="100%" alt="">

### `04 //` CONTRIBUTION ACTIVITY

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/brij-ptl/brij-ptl/output/github-contribution-grid-snake-dark.svg">
  <img width="100%" alt="GitHub contribution grid snake animation for brij-ptl" src="https://raw.githubusercontent.com/brij-ptl/brij-ptl/output/github-contribution-grid-snake.svg">
</picture>

<sub>Generated from GitHub's eligible contribution graph via GitHub Actions on the `output` branch (refreshes every 6 hours and on manual dispatch).</sub>

<img src="assets/divider-lab.svg" width="100%" alt="">

### `05 //` PROBLEM SOLVING

Consistent algorithmic practice in `C++` covering data structures, problem decomposition, and complexity-aware implementations.

- **Repository:** [github.com/brij-ptl/Problem-Solving](https://github.com/brij-ptl/Problem-Solving)
- **LeetCode:** [leetcode.com/u/brijptl](https://leetcode.com/u/brijptl/)
- **CodeChef:** [codechef.com/users/brijptl](https://www.codechef.com/users/brijptl/)

<img src="assets/divider-lab.svg" width="100%" alt="">

### `06 //` CONTACT

Open to technical discussions around machine learning engineering, AI system design, LLM applications, and collaborative builds.

**Portfolio** · [brij-ptl.github.io/brij-ptl](https://brij-ptl.github.io/brij-ptl/) &nbsp;&nbsp;|&nbsp;&nbsp; **Email** · [brijpatel.270@gmail.com](mailto:brijpatel.270@gmail.com) &nbsp;&nbsp;|&nbsp;&nbsp; **LinkedIn** · [brij-patel-6478b732a](https://www.linkedin.com/in/brij-patel-6478b732a)

<br>

<img src="assets/footer-lab.svg" width="100%" alt="Brij Patel — AI Systems Engineering">
