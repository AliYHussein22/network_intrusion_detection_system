![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-Backend-lightgrey?style=flat-square&logo=flask)
![LightGBM](https://img.shields.io/badge/LightGBM-ML%20Engine-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

# Sentinel-X: AI-Powered Network Guardian

Sentinel-X is a machine learning-based Network Intrusion Detection System (NIDS) with a real-time web dashboard for monitoring and classifying cyber threats. It was built as a final-year project and covers the full pipeline from raw packet features to a live visual interface.

---

## Dashboard Preview

*(Add a screenshot here — drag and drop an image into this section on GitHub)*

---

## Overview

The system evaluates network traffic in real-time and can identify the following threat categories:

- Denial of Service (DoS)
- Distributed Denial of Service (DDoS)
- Port Scans
- Brute Force attempts
- Infiltrations
- Botnet activities

The project has two main components:

1. A Python/Flask backend that loads pre-trained Scikit-Learn and LightGBM models.
2. A static HTML/CSS/JavaScript frontend dashboard with a dark high-contrast interface.

---

## Architecture

### Machine Learning Pipeline

The detection engine is trained on the NSL-KDD dataset and uses four algorithms to produce ensemble-style confidence scores:

| Model | Role |
|-------|------|
| Random Forest | Primary inference engine |
| LightGBM | Optimized for speed |
| SVM | Support vector classification |
| DNN | Deep neural network |

The models require over 70 features to make a prediction. Since the GUI only exposes 13 manual slider inputs, the backend uses an imputation mechanism (`class_baselines.json`) to fill in the missing features using statistical baselines derived from each threat class. This keeps the models stable without requiring the user to input every feature manually.

### Frontend Dashboard

The GUI (`sentinel-x-gui.html`) runs entirely in the browser and talks to the backend through a single REST endpoint (`/predict_all`). It has eight views:

- Traffic Analysis (Dashboard)
- Threat Intelligence (Hunt)
- Model Performance (Lab)
- Feature Explorer
- Model Comparison
- Scenarios (Payload Injector)
- Rules & Policies

---

## Installation

Clone the repo and install dependencies:

```bash
git clone https://github.com/YOUR_USERNAME/sentinel-x.git
cd sentinel-x
pip install -r requirements.txt
```

Then download the dataset and models (see below) before running the backend.

---

## Dataset & Pre-trained Models

These are not included in the repository because of file size.

| Resource | Where to get it | Where to put it |
|----------|-----------------|-----------------|
| NSL-KDD Dataset | [University of New Brunswick](https://www.unb.ca/csd/security/nsl.html) | `data/` |
| Pre-trained models (`.pkl` files) | [Google Drive](#) *(replace with your link)* | `models/` |

---

## Running the Project

### Full Machine Learning Mode

This connects the dashboard to the live backend and runs real model inference.

```bash
python app.py
```

The server starts on port 5000. Open `gui/sentinel-x-gui.html` in any modern browser. The System Status indicator in the sidebar will show a green **ONLINE** badge when the connection is established.

### Simulation Mode

Use this if you don't have the models or just want to demo the interface.

1. Make sure `app.py` is not running.
2. Open `gui/sentinel-x-gui.html` directly in your browser.
3. The dashboard will show an orange **OFFLINE** badge and fall back to an internal simulation that generates realistic probabilities and threat logs automatically.

---

## Features

- **Threat Audio Engine** — plays a multi-layered alarm on detection. The audio unlocks on first user interaction to comply with browser autoplay restrictions.
- **Real-Time Radar** — plots incoming traffic visually and highlights anomalies in red.
- **Scenario Injector** — lets you simulate specific attack types and observe the model's response in real time.
- **Model Comparison Matrix** — shows accuracy, F1-score, false positive rate, and latency for all four models side by side.

---

## Project Structure

```
sentinel-x/
├── app.py                  # Flask server and API endpoints
├── predict.py              # Command-line script for testing model inference locally
├── requirements.txt        # Python dependencies
├── models/                 # Trained .pkl files and class_baselines.json (download separately)
├── data/                   # NSL-KDD dataset (download separately)
├── gui/
│   └── sentinel-x-gui.html # Main dashboard (threat audio encoded as Base64 inline)
├── notebooks/              # Jupyter notebooks for preprocessing and model training
└── figures/                # Saved plots and visualizations
```

---

## Requirements

```
Flask
Flask-CORS
NumPy
scikit-learn
LightGBM
joblib
```

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

## Acknowledgements

- Dataset: [NSL-KDD, University of New Brunswick](https://www.unb.ca/csd/security/nsl.html)
- Libraries: [scikit-learn](https://scikit-learn.org/), [LightGBM](https://lightgbm.readthedocs.io/)
