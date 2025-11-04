# 🩺 Health Data Project — Dataset Subset Generator & EDA Reports

This project provides a minimal, modular Python backend setup for analyzing healthcare datasets.
It includes tools to **generate smaller subsets** for faster experimentation and to **create automated exploratory data analysis (EDA) reports** using `ydata-profiling`.

---

## 📁 Project structure

```
backend/
├── src/
│   ├── config/
│   │   ├── __init__.py
│   │   └── config.py
│   ├── generate_subset.py
│   ├── analyse.py
│   └── __init__.py
├── data/
│   ├── healthcare_dataset.csv
│   └── healthcare_dataset_subset.csv
├── reports/
│   └── profiling_report_20251103_135212_a3f2d9.html
├── .env.local
├── requirements.txt
└── README.md
```

---

## ⚙️ Environment setup

### 1. Create and activate a virtual environment

```bash
cd backend
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

Example `requirements.txt`:

```
pandas
python-dotenv
ydata-profiling
```

---

## 🧾 Configuration

The scripts use environment variables defined in `.env.local` at the root of the `backend/` folder.

Example:

```ini
DATA_FOLDER=data
DATA_SET=healthcare_dataset.csv
DATA_SUBSET=healthcare_dataset_subset.csv
DEBUG=1
```

> 🔹 The `DEBUG` flag (optional) prints diagnostic information to verify that paths and environment variables are correctly loaded.

---

## 🚀 How to generate a subset

From inside the `backend` folder, run:

```bash
python -m src.generate_subset
```

If everything is configured correctly, you should see:

```
🔍 DEBUG ENV VARIABLES:
BASE_DIR = /path/to/backend
DATA_FOLDER = data
DATA_SET = healthcare_dataset.csv
DATA_SUBSET = healthcare_dataset_subset.csv
✅ Subset saved to: /path/to/backend/data/healthcare_dataset_subset.csv
```

The script:

* Loads the original dataset defined in `.env.local`
* Randomly samples 1,000 rows (`random_state=42` for reproducibility)
* Saves the subset to the `data/` folder

---

## 📊 Automated EDA Report (`analyse.py`)

Once the subset is ready, you can run the automated **exploratory data analysis** (EDA) report:

```bash
python -m src.analyse
```

### 🔍 What it does

* Loads the dataset defined in your config (`DATASET_PATH`)
* Generates a **comprehensive interactive HTML report** using [`ydata-profiling`](https://github.com/ydataai/ydata-profiling)
* Automatically creates a `reports/` folder (if not present)
* Saves the output as a **uniquely named file**, such as:

```
reports/profiling_report_20251103_135212_a3f2d9.html
```

### 🧠 Report summary

Each generated report includes:

| Section            | Description                                                            |
| ------------------ | ---------------------------------------------------------------------- |
| **Overview**       | Dataset dimensions, missing values, duplicate rows                     |
| **Variables**      | Distribution, unique values, type inference, data quality              |
| **Interactions**   | Pairwise correlations and scatter matrices                             |
| **Correlations**   | Pearson, Spearman, Kendall coefficients                                |
| **Missing Values** | Visual heatmaps of missing data patterns                               |
| **Sample Data**    | Random sample of dataset rows for quick inspection                     |
| **Warnings**       | Alerts about skewed distributions, constant columns, or data imbalance |

> The generated HTML report can be opened directly in your browser for interactive exploration.

---

### 🧩 Example output

```
📂 Loading dataset from: /path/to/backend/data/healthcare_dataset_subset.csv
⚙️ Generating profiling report...
✅ Report generated successfully:
📁 /path/to/backend/reports/profiling_report_20251103_135212_a3f2d9.html
```

> The script also attempts to **automatically open the report in your default web browser**.

---

## 🧠 Next steps

After generating reports, you can:

* Identify columns with missing or low-quality data
* Detect correlations and redundant variables
* Define hypotheses for feature engineering or modeling
* Integrate selected insights into a **Vue 3 dashboard** for interactive exploration

---

## 🧰 Tech stack

| Component           | Purpose                             |
| ------------------- | ----------------------------------- |
| **Python 3.11+**    | Main backend language               |
| **pandas**          | Data handling and preprocessing     |
| **ydata-profiling** | Automated exploratory data analysis |
| **python-dotenv**   | Environment variable management     |
| **Virtualenv**      | Dependency isolation                |

---

## 🧩 Troubleshooting

| Issue                                        | Possible cause            | Solution                                                  |
| -------------------------------------------- | ------------------------- | --------------------------------------------------------- |
| `FileNotFoundError: Dataset not found`       | Wrong path or filename    | Check `DATA_FOLDER` and dataset names in `.env.local`     |
| `TypeError: join() argument must be str...`  | Missing env vars          | Ensure `.env.local` exists and has all required variables |
| `ModuleNotFoundError: No module named 'src'` | Wrong execution directory | Run from inside `/backend` using `python -m src.analyse`  |

---

## 📜 License

MIT License — free for personal and commercial use.
