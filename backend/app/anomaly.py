import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

def generate_sample_data(n=200):
    np.random.seed(42)

    normal = np.random.normal(loc=50, scale=5, size=n)
    anomalies = np.random.normal(loc=90, scale=2, size=int(n * 0.1))

    data = np.concatenate([normal, anomalies])
    df = pd.DataFrame({"value": data})

    return df

def detect_anomalies(df):
    model = IsolationForest(contamination=0.1, random_state=42)
    df["anomaly"] = model.fit_predict(df[["value"]])
    df["anomaly_label"] = df["anomaly"].apply(lambda x: "Anomaly" if x == -1 else "Normal")
    return df