# 🩺 Diabetes Risk Prediction — CI/CD Training, Serving & Observability

## 📖 Project Overview

This repository implements an end-to-end **MLOps pipeline** for diabetes risk prediction using **MLflow**, **DagsHub**, **GitHub Actions**, **Docker**, **Prometheus**, and **Grafana**.

It automates model retraining, remote experiment tracking, hyperparameter tuning, container image publishing, and real-time inference monitoring.

## 🔗 End-to-End MLOps Architecture

This repository serves as **Part 2 (Model Training, CI/CD & Observability)** of a complete two-part MLOps ecosystem:

1. **Part 1 — Automated Data Pipeline:** [diabetes-mlops-data-pipeline](https://github.com/apriliaaamelani/diabetes-mlops-data-pipeline) — Exploratory Data Analysis (EDA), deduplication, IQR outlier clipping, encoding/scaling, and automated dataset artifact generation via GitHub Actions.

2. **Part 2 — Model Training, CI/CD & Observability (This Repo):** Automated model retraining via MLflow Projects, hyperparameter tuning tracked on [DagsHub MLflow Tracking UI](https://dagshub.com/apriliaaamelani/diabetes-mlflow-tracking), Docker image publishing to [Docker Hub](https://hub.docker.com/r/apriliaaamelani/diabetes-mlflow), and real-time model serving observability with Prometheus & Grafana.

---

## 🔄 End-to-End Workflow

```text
Preprocessed Dataset (from Part 1)
        │
        ▼
Hyperparameter Tuning & Training (Scikit-Learn)
        │
        ▼
Remote MLflow Tracking via DagsHub (Metrics, Plots & Artifacts)
        │
        ▼
GitHub Actions CI (MLflow Project Execution)
        │
        ▼
Automated Docker Image Build & Push to Docker Hub
        │
        ▼
Model Serving & Real-Time Observability (Prometheus + Grafana)
```

## 🛠️ Tech Stack

### Machine Learning & Remote Tracking
- Python
- Scikit-Learn
- Pandas
- NumPy
- MLflow
- DagsHub

### CI/CD & Containerization
- GitHub Actions
- Docker
- Docker Compose
- Docker Hub
- Conda

### Monitoring & Alerting
- Prometheus
- Prometheus Python Client
- Grafana (10+ real-time metrics & 3 automated alerting rules)

## 📂 Repository Structure

```text
diabetes-mlops-training-observability/
├── .github/
│   └── workflows/
│       └── ci-mlflow.yml            # Automated retraining & Docker build pipeline
├── MLProject/
│   ├── MLProject                    # MLflow Project entry point definition
│   ├── conda.yaml                   # Reproducible Conda environment
│   ├── modelling.py                 # Automated CI training script
│   └── diabetes_preprocessing.csv    # Processed clinical dataset
├── monitoring/
│   ├── docker-compose.yml           # Multi-container setup (Prometheus & Grafana)
│   ├── prometheus.yml               # Prometheus scrape configuration
│   ├── prometheus_exporter.py       # Custom inference metrics exporter
│   └── inference.py                 # Model inference serving script
├── assets/                          # Evaluation plots, MLflow UI & Grafana previews
├── modelling_tuning.py              # Hyperparameter tuning & manual DagsHub logging
├── requirements.txt                 # Python dependencies
├── README.md                        # English documentation (Primary)
└── README_ID.md                     # Indonesian documentation
```

## 📊 Model Evaluation Results

Given the class imbalance in the clinical dataset (~8.5% positive diabetes cases), model evaluation focuses on both overall accuracy and positive-class detection metrics logged in DagsHub MLflow.

### Evaluation Metrics

| Metric | Score | Description |
|--------|------:|-------------|
| **Accuracy** | 95.70% | Overall classification accuracy on the test set. |
| **Precision** | 86.18% | Positive predictive value for diabetes cases. |
| **Recall** | 61.94% | Sensitivity in identifying true positive diabetes cases. |
| **F1-Score** | 72.08% | Harmonic mean of precision and recall. |
| **Sensitivity** | 61.94% | Ability to correctly identify patients with diabetes. |
| **Specificity** | 99.02% | Ability to correctly identify patients without diabetes. |
| **ROC AUC** | 96.19% | Model's ability to distinguish between positive and negative classes across classification thresholds. |

## 📈 Experiment Tracking & Observability Previews

- **Remote MLflow Tracking (DagsHub):** Tracks hyperparameters, evaluation metrics, ROC curves, confusion matrices, feature importance plots, and serialized model artifacts across training runs.
- **Prometheus & Grafana Monitoring:** Monitors 10+ real-time serving and system metrics (request latency, prediction throughput, error rates, and resource usage) paired with 3 automated Grafana alerting rules.

### Grafana Real-Time Model Observability

![Grafana Dashboard](assets/grafana_dashboard.png)

### Automated Alerting & Experiment Tracking

| Grafana Alert Rules | DagsHub MLflow Tracking UI |
| :---: | :---: |
| ![Grafana Alerting](assets/grafana_alerting.png) | ![MLflow Dashboard](assets/ssdas.png) |

---

## 🚀 How to Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/apriliaaamelani/diabetes-mlops-training-observability.git
cd diabetes-mlops-training-observability
```

### 2. Run the MLflow Project

```bash
pip install -r requirements.txt
mlflow run MLProject
```

### 3. Start the Monitoring Stack (Prometheus & Grafana)

```bash
cd monitoring
docker-compose up -d
```

### 4. Pull the Pre-built Docker Image

```bash
docker pull apriliaaamelani/diabetes-mlflow:latest
```

---

## 👩‍💻 Author

**Aprilia Melani** — AI & Machine Learning Engineer