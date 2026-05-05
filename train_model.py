# train_model.py
import pandas as pd
import joblib
import os

# 1. Path to CSV
csv_path = os.path.join("data", "medicine_dataset.csv")

# 2. Load CSV
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"CSV file not found at {csv_path}")
df = pd.read_csv(csv_path, dtype=str).fillna("")

# 3. Detect disease column
disease_cols = [col for col in df.columns if 'disease' in col.lower()]
if not disease_cols:
    raise SystemExit("❌ No column containing 'disease' found in CSV!")
disease_col = disease_cols[0]
print(f"Using column '{disease_col}' as the disease column.")

# 4. Create disease -> medicine mapping
disease_medicine_map = {}
for _, row in df.iterrows():
    disease = row[disease_col]
    if disease not in disease_medicine_map:
        disease_medicine_map[disease] = []
    disease_medicine_map[disease].append({
        'medicine': row['name'],
        'substitutes': [row[c] for c in df.columns if c.startswith("substitute") and row[c] != ""],
        'side_effects': [row[c] for c in df.columns if c.startswith("sideeffect") and row[c] != ""]
    })

# 5. Save mapping
mapping_path = "disease_medicine_map.pkl"
joblib.dump(disease_medicine_map, mapping_path)
print(f"✅ Disease-medicine mapping saved as {mapping_path}")
