from backend.app.anomaly import generate_sample_data, detect_anomalies

df = generate_sample_data()
df = detect_anomalies(df)

print(df.head(20))