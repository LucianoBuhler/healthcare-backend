import os
from dotenv import load_dotenv

# Conpute absolute paths
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
ENV_PATH = os.path.join(BASE_DIR, ".env.local")

# Load environment variables
load_dotenv(ENV_PATH)

# Environment vars
DATA_FOLDER = os.getenv("DATA_FOLDER", "data/")
DATASET_FILE = os.getenv("DATASET_FILE")
SUBSET_FILE = os.getenv("SUBSET_FILE")
DATASET = os.getenv("DATASET", "subset")

# File paths
DATASET_PATH = os.path.join(BASE_DIR, DATA_FOLDER, DATASET_FILE)
SUBSET_PATH = os.path.join(BASE_DIR, DATA_FOLDER, SUBSET_FILE)

if DATASET == "full":
  DATASET_FILE = DATASET_PATH
else:
  DATASET_FILE = SUBSET_PATH
  

# === Optional debug ===
if os.getenv("DEBUG", "0") == "1":
  print("🔍 DEBUG ENV VARIABLES:")
  print("DATA_FOLDER =", DATA_FOLDER)
  print("DATASET_FILE =", DATASET_FILE)
  print("SUBSET_FILE =", SUBSET_FILE)
  print("BASE_DIR =", BASE_DIR)
  print("DATASET_PATH =", DATASET_PATH)
  print("SUBSET_PATH =", SUBSET_PATH)
  print("DATASET_FILE =", DATASET_FILE)

# --- Sanity checks ---
if not os.path.exists(DATASET_PATH):
    raise FileNotFoundError(f"Dataset not found at: {DATASET_PATH}")