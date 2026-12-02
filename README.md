# 🛡️ AI-Powered Cyber Attack Detection & Threat Prediction

An educational machine-learning based Network Intrusion Detection System (NIDS) that analyzes network-flow records, identifies suspicious traffic, and displays security insights in an interactive Streamlit dashboard.

> **Project scope:** This repository works with labeled network-flow CSV datasets such as CICIDS2017 and UNSW-NB15. Its dashboard includes a synthetic demo mode for presentation. It does not capture packets directly from a live network in this version.

## ✨ Key Features

- **Network traffic analysis:** Processes numeric flow features such as duration, packet counts, packet lengths, byte rates, protocol, and ports when available.
- **Attack detection:** Random Forest classifier predicts normal versus attack traffic.
- **Anomaly detection:** Isolation Forest is trained as an unsupervised anomaly-detection component.
- **Risk score:** Displays the classifier's attack probability as a 0–100 score.
- **Interactive dashboard:** Shows flow counts, suspicious traffic, risk distribution, and alert records.
- **CSV export:** Download analyzed results for further inspection.
- **Reproducible training:** Train models locally using your downloaded benchmark dataset.

## 🧠 How It Works

1. Download a benchmark dataset and place its CSV files in `data/raw/`.
2. `train.py` loads the CSV files and identifies the target label column.
3. The preprocessing module selects numeric features, handles missing/infinite values, and converts labels into Normal/Attack classes.
4. A Random Forest model learns patterns from labeled network flows.
5. An Isolation Forest model learns the normal-flow distribution for anomaly detection research/extension.
6. The trained Random Forest is used by the dashboard to score uploaded CSV traffic.
7. Streamlit presents predictions, risk scores, and suspicious-flow alerts.

### Output

| Field | Meaning |
|---|---|
| Prediction | Normal or Suspicious |
| Risk Score | Estimated attack probability from 0 to 100 |
| Attack Category | Binary attack indicator in this baseline version |

**Note:** The current classifier is binary (Normal/Attack). It does not yet reliably identify individual attack families such as DDoS, PortScan, or Brute Force. Multi-class attack-family classification is a planned extension.

## 🧰 Tech Stack

- Python
- Pandas and NumPy
- Scikit-learn
- Random Forest
- Isolation Forest
- Streamlit
- Plotly
- Joblib

## 📁 Project Structure

```text
ai-cyber-threat-detection/
├── app.py
├── train.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   ├── raw/                 # Put downloaded dataset CSV files here
│   └── processed/
├── models/                  # Trained model files are generated here
└── src/
    ├── __init__.py
    ├── data_utils.py
    ├── training.py
    ├── predictor.py
    └── simulator.py
```

## ⚙️ Installation (Windows)

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-cyber-threat-detection.git
cd ai-cyber-threat-detection
```

### 2. Create a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Add a dataset

Download CICIDS2017 or UNSW-NB15. Copy the extracted CSV file(s) into:

```text
data/raw/
```

Do not upload large raw datasets to GitHub. The `.gitignore` file excludes them.

### 5. Train the models

```bash
python train.py
```

This creates model artifacts in `models/`. The training script prints binary classification metrics. Keep the generated model files locally; retrain after cloning.

### 6. Launch the dashboard

```bash
streamlit run app.py
```

Open the local URL shown in the terminal, usually `http://localhost:8501`.

## 🧪 Demo Mode

Choose **Demo traffic** in the sidebar to explore the dashboard without downloading a dataset. These generated records are synthetic and are for interface demonstration only. If no trained model exists, demo classifications are illustrative rules, not machine-learning predictions.

For actual model predictions, train the project and upload a compatible network-flow CSV through the dashboard.

## 📊 Evaluation

The training script reports:
- Accuracy
- Precision
- Recall
- F1-score
- Classification report

For a stronger academic evaluation, also report a confusion matrix, per-class recall, false-positive rate, and test on a separate dataset or time-based split. Avoid presenting training-set accuracy as test performance.

## 🔐 Responsible Use

Use this project only on networks and datasets you are authorized to monitor. The supplied benchmark datasets are for research and education. This project is a prototype and must not be treated as a production firewall, endpoint protection system, or guaranteed early-warning service.

## 🚀 Future Enhancements

- Multi-class attack-family classification (DDoS, DoS, PortScan, Bot, Brute Force, etc.).
- Integrate XGBoost and compare model performance.
- Connect Isolation Forest anomaly scores to dashboard alerts.
- Add authorized live packet/flow ingestion using tools such as Zeek or CICFlowMeter.
- Add alert history, timestamps, severity levels, and configurable thresholds.
- Add authentication and deployment hardening.

## 📚 Datasets

- **CICIDS2017:** https://www.unb.ca/cic/datasets/ids-2017.html
- **UNSW-NB15:** https://research.unsw.edu.au/projects/unsw-nb15-dataset

Read each dataset's terms and cite the original dataset publication in your report.

## 👨‍💻 Author

**Your Name**  
AI/ML and Cybersecurity Project

## 📄 License

This source code is provided under the MIT License. Benchmark datasets retain their original owners' terms and licenses.
