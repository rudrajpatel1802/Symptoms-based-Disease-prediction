import pandas as pd
import numpy as np
import pickle
from sklearn.ensemble import RandomForestClassifier

# ==========================
# 1️⃣ LOAD ALL DATASETS
# ==========================

main_df = pd.read_csv("dataset.csv")
description_df = pd.read_csv("symptom_Description.csv")
precaution_df = pd.read_csv("symptom_precaution.csv")
severity_df = pd.read_csv("Symptom-severity.csv")

# Clean all datasets
main_df = main_df.fillna("").apply(lambda x: x.astype(str).str.lower().str.strip())
description_df = description_df.fillna("").apply(lambda x: x.astype(str).str.lower().str.strip())
precaution_df = precaution_df.fillna("").apply(lambda x: x.astype(str).str.lower().str.strip())
severity_df = severity_df.fillna("").apply(lambda x: x.astype(str).str.lower().str.strip())

# ==========================
# 2️⃣ PROCESS SYMPTOMS
# ==========================

symptom_cols = [col for col in main_df.columns if "symptom" in col.lower()]

all_symptoms = set()
for col in symptom_cols:
    all_symptoms.update(main_df[col].unique())

all_symptoms.discard("")
all_symptoms = sorted(all_symptoms)

# ==========================
# 3️⃣ CREATE FEATURE MATRIX
# ==========================

X = []
y = main_df["Disease"]

for _, row in main_df.iterrows():
    disease_symptoms = set(row[symptom_cols])
    X.append([1 if symptom in disease_symptoms else 0 for symptom in all_symptoms])

X = np.array(X)

# ==========================
# 4️⃣ TRAIN MODEL
# ==========================

model = RandomForestClassifier()
model.fit(X, y)

# ==========================
# 5️⃣ CREATE DICTIONARIES
# ==========================

# Disease → Description
disease_description = dict(zip(description_df["Disease"], description_df["Description"]))

# Disease → Precautions (4 precautions)
disease_precautions = {}

for _, row in precaution_df.iterrows():
    disease = row["Disease"]
    precautions = [row[col] for col in precaution_df.columns if "precaution" in col.lower()]
    disease_precautions[disease] = precautions

# Symptom → Severity score
symptom_severity = dict(zip(severity_df["Symptom"], severity_df["weight"]))

# ==========================
# 6️⃣ SAVE EVERYTHING
# ==========================

pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(all_symptoms, open("symptoms.pkl", "wb"))
pickle.dump(disease_description, open("description.pkl", "wb"))
pickle.dump(disease_precautions, open("precautions.pkl", "wb"))
pickle.dump(symptom_severity, open("severity.pkl", "wb"))

print("✅ Model and all supporting data saved successfully!")