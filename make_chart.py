from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(Path("outputs/metrics_log.csv"))

plt.figure(figsize=(7, 3.8), dpi=300)
plt.plot(df["window"], df["ops"], marker="o", label="Operations per window")
anomalies = df[df["pred_anomaly"] == 1]
plt.scatter(anomalies["window"], anomalies["ops"], s=90, zorder=5, label="Predicted anomaly")
plt.xlabel("Time Window Index")
plt.ylabel("Operations Count")
plt.title("NoSQL Access Windows and Detected Anomalies")
plt.legend()
plt.tight_layout()
plt.savefig("outputs/fig_anomaly_windows.png", dpi=300)
print("Saved outputs/fig_anomaly_windows.png")
