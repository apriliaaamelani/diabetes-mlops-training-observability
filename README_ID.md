# 🩺 Prediksi Risiko Diabetes — CI/CD Training, Serving & Observability

## 📖 Gambaran Umum Proyek

Repository ini mengimplementasikan pipeline **MLOps end-to-end** untuk prediksi risiko diabetes menggunakan **MLflow**, **DagsHub**, **GitHub Actions**, **Docker**, **Prometheus**, dan **Grafana**.

Proyek ini mengotomatisasi pelatihan ulang model, pelacakan eksperimen secara remote, optimasi hyperparameter, publikasi Docker image, serta pemantauan inferensi model secara real-time.

## 🔗 Arsitektur MLOps End-to-End

Repository ini merupakan **Bagian 2 (Model Training, CI/CD & Observability)** dari ekosistem MLOps yang terdiri dari dua bagian:

1. **Bagian 1 — Pipeline Data Otomatis:** [diabetes-mlops-data-pipeline](https://github.com/apriliaaamelani/diabetes-mlops-data-pipeline) — Meliputi Exploratory Data Analysis (EDA), penghapusan data duplikat, penanganan outlier menggunakan IQR clipping, encoding, scaling, serta pembuatan artefak dataset secara otomatis melalui GitHub Actions.

2. **Bagian 2 — Model Training, CI/CD & Observability (Repository Ini):** Pelatihan ulang model secara otomatis menggunakan MLflow Projects, optimasi hyperparameter yang dilacak melalui [DagsHub MLflow Tracking UI](https://dagshub.com/apriliaaamelani/diabetes-mlflow-tracking), publikasi Docker image ke [Docker Hub](https://hub.docker.com/r/apriliaaamelani/diabetes-mlflow), serta pemantauan model serving secara real-time menggunakan Prometheus dan Grafana.

---

## 🔄 Alur Kerja End-to-End

```text
Dataset Hasil Preprocessing (dari Bagian 1)
        │
        ▼
Optimasi Hyperparameter & Pelatihan Model (Scikit-Learn)
        │
        ▼
Remote MLflow Tracking melalui DagsHub (Metrik, Grafik & Artefak)
        │
        ▼
GitHub Actions CI (Eksekusi MLflow Project)
        │
        ▼
Build & Push Docker Image secara Otomatis ke Docker Hub
        │
        ▼
Model Serving & Observability Real-Time (Prometheus + Grafana)
```

## 🛠️ Teknologi yang Digunakan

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
- Grafana (10+ metrik real-time dan 3 aturan alert otomatis)

## 📂 Struktur Repository

```text
diabetes-mlops-training-observability/
├── .github/
│   └── workflows/
│       └── ci-mlflow.yml            # Pipeline pelatihan ulang & build Docker otomatis
├── MLProject/
│   ├── MLProject                    # Definisi entry point MLflow Project
│   ├── conda.yaml                   # Environment Conda yang reproducible
│   ├── modelling.py                 # Script pelatihan otomatis melalui CI
│   └── diabetes_preprocessing.csv   # Dataset klinis hasil preprocessing
├── monitoring/
│   ├── docker-compose.yml           # Konfigurasi multi-container Prometheus & Grafana
│   ├── prometheus.yml               # Konfigurasi scraping Prometheus
│   ├── prometheus_exporter.py       # Exporter metrik inferensi khusus
│   └── inference.py                 # Script untuk model inference serving
├── assets/                          # Grafik evaluasi, tampilan MLflow & Grafana
├── modelling_tuning.py              # Optimasi hyperparameter & logging manual ke DagsHub
├── requirements.txt                 # Dependensi Python
├── README.md                        # Dokumentasi utama Bahasa Inggris
└── README_ID.md                     # Dokumentasi Bahasa Indonesia
```

## 📊 Hasil Evaluasi Model

Mengingat adanya ketidakseimbangan kelas (*class imbalance*) pada dataset klinis, dengan sekitar 8,5% kasus positif diabetes, evaluasi model difokuskan pada akurasi keseluruhan serta metrik deteksi kelas positif yang tercatat dalam DagsHub MLflow.

### Metrik Evaluasi

| Metrik | Skor | Deskripsi |
|--------|-----:|-----------|
| **Accuracy** | 95.70% | Tingkat akurasi klasifikasi keseluruhan pada data pengujian. |
| **Precision** | 86.18% | Proporsi kasus diabetes yang benar-benar positif dari seluruh prediksi positif. |
| **Recall** | 61.94% | Kemampuan model dalam mendeteksi kasus diabetes yang sebenarnya positif. |
| **F1-Score** | 72.08% | Rata-rata harmonik antara precision dan recall. |
| **Sensitivity** | 61.94% | Kemampuan model dalam mengidentifikasi pasien yang benar-benar mengalami diabetes. |
| **Specificity** | 99.02% | Kemampuan model dalam mengidentifikasi pasien yang tidak mengalami diabetes. |
| **ROC AUC** | 96.19% | Kemampuan model dalam membedakan kelas positif dan negatif pada berbagai ambang batas klasifikasi. |

## 📈 Pelacakan Eksperimen & Observability

- **Remote MLflow Tracking (DagsHub):** Melacak hyperparameter, metrik evaluasi, kurva ROC, confusion matrix, grafik feature importance, serta artefak model yang telah diserialisasi pada setiap proses pelatihan.
- **Monitoring Prometheus & Grafana:** Memantau lebih dari 10 metrik serving dan sistem secara real-time, termasuk latensi permintaan, throughput prediksi, tingkat kesalahan, serta penggunaan sumber daya, yang dilengkapi dengan 3 aturan alert otomatis di Grafana.

### Observability Model Real-Time dengan Grafana

![Grafana Dashboard](assets/grafana_dashboard.png)

### Alert Otomatis & Pelacakan Eksperimen

| Aturan Alert Grafana | Tampilan DagsHub MLflow Tracking |
| :---: | :---: |
| ![Grafana Alerting](assets/grafana_alerting.png) | ![MLflow Dashboard](assets/ssdas.png) |

---

## 🚀 Cara Menjalankan Proyek Secara Lokal

### 1. Clone Repository

```bash
git clone https://github.com/apriliaaamelani/diabetes-mlops-training-observability.git
cd diabetes-mlops-training-observability
```

### 2. Jalankan MLflow Project

```bash
pip install -r requirements.txt
mlflow run MLProject
```

### 3. Jalankan Monitoring Stack (Prometheus & Grafana)

```bash
cd monitoring
docker-compose up -d
```

### 4. Unduh Docker Image yang Telah Dipublikasikan

```bash
docker pull apriliaaamelani/diabetes-mlflow:latest
```

---

## 👩‍💻 Penulis

**Aprilia Melani** — AI & Machine Learning Engineer