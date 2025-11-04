import os
import uuid
import pandas as pd
from datetime import datetime
from ydata_profiling import ProfileReport
from src.config import DATASET_FILE

# --- CONFIG ---
REPORTS_DIR = os.path.join(os.path.dirname(__file__), "../reports")

# Ensure reports folder exists
os.makedirs(REPORTS_DIR, exist_ok=True)

# --- 1. Load Data ---
print("📂 Loading dataset from:", DATASET_FILE)
df = pd.read_csv(DATASET_FILE)

# --- 2. Quick Data Overview ---
print("\n🔍 First 5 rows:")
print(df.head(), "\n")

print("🧩 DataFrame Info:")
df.info()
print("\n📊 Summary statistics:")
print(df.describe())

# --- 3. Generate unique report filename ---
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
unique_id = uuid.uuid4().hex[:6]
report_filename = f"profiling_report_{timestamp}_{unique_id}.html"
report_path = os.path.join(REPORTS_DIR, report_filename)

# --- 4. Auto EDA (Exploratory Data Analysis) ---
print("\n⚙️ Generating profiling report...")
profile = ProfileReport(df, title="Health Data Profiling", explorative=True)
profile.to_file(report_path)

print(f"\n✅ Report generated successfully:")
print(f"📁 {report_path}")

# (Optional) open automatically on browser:
try:
    import webbrowser
    webbrowser.open(f"file://{os.path.abspath(report_path)}")
except Exception:
    pass
