
import pandas as pd
from src.config import DATASET_PATH, SUBSET_PATH

# --- Load and sample dataset ---
print(f"📥 Loading dataset from: {DATASET_PATH}")
df = pd.read_csv(DATASET_PATH)

print(f"✅ Dataset loaded: {len(df):,} rows, {len(df.columns)} columns")

# Create randon subset (sample)
subset_df = df.sample(n=min(1000, len(df)), random_state=42)

# --- Save subset ---
subset_df.to_csv(SUBSET_PATH, index=False)
print(f"💾 Subset saved to: {SUBSET_PATH}")
print(f"📊 Subset size: {len(subset_df):,} rows")