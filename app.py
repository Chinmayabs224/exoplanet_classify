import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import (accuracy_score, f1_score, classification_report,
                             ConfusionMatrixDisplay, roc_auc_score, roc_curve)
import joblib, warnings, pathlib, json
warnings.filterwarnings("ignore")
RANDOM_STATE = 42

CSV_FILE = "cumulative_2025.10.03_09.19.15_with_flux.csv"
df = pd.read_csv(CSV_FILE, comment='#', low_memory=False)
print("Rows:", df.shape[0])
df.head()


def build_features(data: pd.DataFrame) -> pd.DataFrame:
    d = data.copy()
    d["log_flux_drop"] = np.log10(d["flux_drop_ppm"] + 1)
    d["depth_per_dur"] = d["koi_depth"] / (d["koi_duration"] + 1e-6)
    d["impact"]        = d["koi_impact"]
    d["even_odd"]      = d["koi_fpflag_co"]
    d["snr"]           = d["koi_model_snr"]
    d["st_rad"]        = d["koi_srad"]
    return d

df = build_features(df)

FEATURES = ["log_flux_drop", "depth_per_dur", "impact",
            "even_odd", "snr", "st_rad"]


df["label"] = (df["koi_disposition"] == "CONFIRMED").astype(int)
print(df.label.value_counts())


X = df[FEATURES].astype(float)
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.30,
    random_state=RANDOM_STATE,
    stratify=y)

print(f"Train: {X_train.shape[0]}  |  Test: {X_test.shape[0]}")
print("Train class balance:", y_train.value_counts(normalize=True).round(3))


pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", RandomForestClassifier(
        n_estimators=600,
        max_depth=None,
        class_weight="balanced",
        random_state=RANDOM_STATE,
        n_jobs=-1))
])

pipe.fit(X_train, y_train)


y_pred   = pipe.predict(X_test)
y_prob   = pipe.predict_proba(X_test)[:, 1]  # probability of class 1 (planet)

acc = accuracy_score(y_test, y_pred)
f1  = f1_score(y_test, y_pred)

print("=== HOLD-OUT RESULTS ===")
print(f"Accuracy : {acc:.3f}")
print(f"F1-score  : {f1:.3f}")
print("\nDetailed report:\n", classification_report(y_test, y_pred,
      target_names=["False Positive", "Confirmed Planet"]))

ConfusionMatrixDisplay.from_predictions(y_test, y_pred,
    display_labels=["FP", "Planet"], cmap="Blues")
plt.title("Confusion matrix – 30 % hold-out")
plt.show()


# Mission Distribution Visualization
if 'koi_mission' in df.columns or 'mission' in df.columns:
    mission_col = 'koi_mission' if 'koi_mission' in df.columns else 'mission'
    plt.figure(figsize=(10, 6))
    mission_counts = df[mission_col].value_counts()
    plt.bar(mission_counts.index, mission_counts.values, color='#1e3a5f')
    plt.xlabel('Mission', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.title('Candidates by Mission', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()
else:
    print("Note: Mission column not found in dataset. Skipping mission distribution plot.")


new_point = pd.DataFrame([{
    "flux_drop_ppm": 450,       # Earth-like depth
    "koi_depth": 450,
    "koi_duration": 3.0,
    "koi_impact": 0.2,
    "koi_fpflag_co": 0,         # no even-odd mismatch
    "koi_model_snr": 15.0,
    "koi_srad": 1.0             # Sun-like star
}])

new_point = build_features(new_point)
new_X = new_point[FEATURES]

pred_class = pipe.predict(new_X)[0]
pred_prob  = pipe.predict_proba(new_X)[0, 1]

print("=== NEW DATA-POINT PREDICTION ===")
print("Features:", new_X.iloc[0].to_dict())
print(f"Model class : {'CONFIRMED PLANET' if pred_class else 'FALSE POSITIVE'}")
print(f"Planet probability : {pred_prob:.2%}")


joblib.dump(pipe, "kepler_rf_planet_classifier.joblib")
print("Model saved → kepler_rf_planet_classifier.joblib")


import numpy as np
np.random.seed(42)

test_idx = np.random.choice(X_test.index)   # random row index
true_label   = y_test.loc[test_idx]         # 0 or 1
test_row_X   = X_test.loc[[test_idx]]       # keep 2-D shape for sklearn



pred_label = pipe.predict(test_row_X)[0]
pred_prob  = pipe.predict_proba(test_row_X)[0, 1]  # probability of class 1 (planet)


kepid = df.loc[test_idx, "kepid"]
kepoi = df.loc[test_idx, "kepoi_name"]

print("=== REAL TEST-SET DATA POINT ===")
print(f"KEPLER_ID  : {kepid}")
print(f"KOI_NAME   : {kepoi}")
print(f"True label : {'CONFIRMED PLANET' if true_label else 'FALSE POSITIVE'}")
print(f"Predicted  : {'CONFIRMED PLANET' if pred_label else 'FALSE POSITIVE'}")
print(f"Planet probability : {pred_prob:.2%}")
print("\nInput features (scaled internally):")
display(test_row_X.T)