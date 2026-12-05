# Heart Clinical Treatment Recommendation System

A machine learning web application that assists healthcare professionals in evaluating whether **Aspirin** or **Heparin** treatment is recommended for heart failure patients based on clinical features.

It provides both a **Flask REST API** backend (powered by `scikit-learn` models) and an interactive **HTML/CSS/Bootstrap/JavaScript** frontend, including standalone browser-based inference modes.

---

## Key Features

- **Dual Treatment Prediction**: Predicts recommendations, probability scores, and confidence levels for both **Aspirin** and **Heparin**.
- **Multiple ML Models**: Uses Support Vector Machine (SVM with RBF kernel) as the primary API model, and supports exporting/evaluating Logistic Regression, Random Forest, SVM, and XGBoost parameters (`export_models.py`).
- **Clinical Web Interface**:
  - `index.html` — Landing page and overview
  - `login.html` / `registration.html` — Client-side authentication flow
  - `dashboard.html` — Overview of analyses and quick navigation
  - `inputs.html` — Clinical data entry form for all 12 patient features
  - `results.html` / `results-updated.html` — Recommendation display with probability and confidence metrics
- **Flexible Backend Options**:
  - `app.py` — Full Flask API with `/health`, `/predict`, `/train`, and `/model-info` endpoints
  - `simple_app.py` — Simplified Flask API loading pickled models
  - `minimal_app.py` — Lightweight server with fallback to Python's built-in HTTP server if Flask is not installed

---

## Dataset & Input Features

The dataset (`new heart clinical.csv`, 299 patient records) includes **12 clinical input features** and predicts two treatment targets (`aspirin` and `heparin`):

| Feature | Description |
| :--- | :--- |
| `age` | Patient age (years) |
| `anaemia` | Decrease of red blood cells or hemoglobin (`0` = No, `1` = Yes) |
| `creatinine_phosphokinase` | Level of the CPK enzyme in the blood (mcg/L) |
| `diabetes` | Whether the patient has diabetes (`0` = No, `1` = Yes) |
| `ejection_fraction` | Percentage of blood leaving the heart at each contraction (%) |
| `high_blood_pressure` | Whether the patient has hypertension (`0` = No, `1` = Yes) |
| `platelets` | Platelets in the blood (kiloplatelets/mL) |
| `serum_creatinine` | Level of serum creatinine in the blood (mg/dL) |
| `serum_sodium` | Level of serum sodium in the blood (mEq/L) |
| `sex` | Biological sex (`0` = Female, `1` = Male) |
| `smoking` | Whether the patient smokes (`0` = No, `1` = Yes) |
| `time` | Follow-up period (days) |

**Targets:**
- `aspirin` (`0` = Not Recommended, `1` = Recommended)
- `heparin` (`0` = Not Recommended, `1` = Recommended)

---

## Project Structure

```text
heart-clinical-system/
├── app.py                     # Main Flask REST API server (port 5000)
├── simple_app.py              # Simplified Flask server using pickle models
├── minimal_app.py             # Minimal server with standard-library fallback
├── new heart clinical.csv     # Clinical dataset (299 records)
├── models/                    # Pre-trained .pkl models, scaler, and JSON parameters
├── css/ & styles.css          # Stylesheets
├── js/                        # Frontend logic (auth, dashboard, inputs, models, results)
├── *.html                     # Web UI pages (index, login, registration, dashboard, inputs, results)
├── api-client.js              # Frontend API client connecting to http://localhost:5000
├── setup_models.py            # Trains and saves SVM models + scaler via joblib
├── export_models.py           # Trains LR, RF, SVM, XGBoost and exports parameters to JSON
├── simple_setup.py            # Trains and saves SVM models + feature names via pickle
├── minimal_setup.py           # Minimal setup script to generate pickled models
├── quick_setup.bat / .sh      # Quick environment check, model setup, and server launch scripts
├── requirements.txt           # Core Python dependencies
└── requirements-fixed.txt     # Updated pinned Python dependencies
```

---

## Getting Started

### Prerequisites

- **Python 3.8+**
- Modern web browser (Chrome, Edge, Firefox)

### 1. Clone the Repository

```bash
git clone https://github.com/hakams579/Heart-clinical-system.git
cd Heart-clinical-system
```

### 2. Install Python Dependencies

```bash
pip install -r requirements-fixed.txt
```
*(Or use `pip install -r requirements.txt` if targeting those exact versions.)*

### 3. Train / Verify Models (Optional)

Pre-trained models are already included in the `models/` directory. To retrain them from `new heart clinical.csv`:

```bash
python setup_models.py
```

Or on Windows, run the quick setup script:

```bat
quick_setup.bat
```

### 4. Start the Backend API

```bash
python app.py
```

The API server starts at `http://localhost:5000`.

### 5. Open the Frontend

Open `index.html` in your browser (or serve the folder with a static server such as VS Code **Live Server** or `python -m http.server 8000` and visit `http://localhost:8000`).

---

## API Endpoints (`app.py`)

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Returns server status and whether models are loaded |
| `GET` | `/model-info` | Returns model type (`SVM`, `rbf` kernel), features, and targets |
| `POST` | `/train` | Trains models from a CSV path (defaults to `new heart clinical.csv`) |
| `POST` | `/predict` | Accepts patient JSON with the 12 clinical features and returns Aspirin & Heparin recommendations |

### Example `/predict` Request

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "P001",
    "age": 65,
    "anaemia": 0,
    "creatinine_phosphokinase": 582,
    "diabetes": 0,
    "ejection_fraction": 20,
    "high_blood_pressure": 1,
    "platelets": 265000,
    "serum_creatinine": 1.9,
    "serum_sodium": 130,
    "sex": 1,
    "smoking": 0,
    "time": 4
  }'
```

---

## Disclaimer

This application is intended for **educational and clinical decision-support research purposes only**. It must not be used as a substitute for professional medical judgment, diagnosis, or treatment.
