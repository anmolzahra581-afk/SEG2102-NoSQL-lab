import time
from pathlib import Path
import pandas as pd
from pymongo import MongoClient
from sklearn.ensemble import IsolationForest
from sklearn.metrics import precision_recall_fscore_support

URI = "mongodb://localhost:27017/"
OUT_DIR = Path("outputs")
OUT_DIR.mkdir(exist_ok=True)


def main():
    client = MongoClient(URI, serverSelectionTimeoutMS=5000)
    col = client["seg2102_demo"]["orders"]

    # Seed 500 synthetic records
    col.delete_many({})
    col.insert_many([
        {"order_id": i, "amount": 25 + (i % 40), "status": "ok"}
        for i in range(500)
    ])

    rows = []

    # 12 normal traffic windows
    for w in range(12):
        t0 = time.perf_counter()
        _ = list(col.find({"status": "ok"}).limit(50))
        latency_ms = (time.perf_counter() - t0) * 1000.0
        rows.append({
            "window": w,
            "ops": 50,
            "deletes": 0,
            "latency_ms": round(latency_ms, 3),
            "label": 0,
        })

    # 3 anomalous burst windows (full scan + batch delete)
    for w in range(12, 15):
        t0 = time.perf_counter()
        _ = list(col.find({}))
        res = col.delete_many({"order_id": {"$lt": 50}})
        latency_ms = (time.perf_counter() - t0) * 1000.0
        rows.append({
            "window": w,
            "ops": 600,
            "deletes": res.deleted_count,
            "latency_ms": round(latency_ms, 3),
            "label": 1,
        })

    df = pd.DataFrame(rows)
    model = IsolationForest(n_estimators=200, contamination=0.2, random_state=42)
    preds = model.fit_predict(df[["ops", "deletes", "latency_ms"]])
    df["pred_anomaly"] = (preds == -1).astype(int)

    precision, recall, f1, _ = precision_recall_fscore_support(
        df["label"], df["pred_anomaly"], average="binary", zero_division=0
    )

    csv_path = OUT_DIR / "metrics_log.csv"
    df.to_csv(csv_path, index=False)

    print(df.to_string(index=False))
    print(f"\nPrecision={precision:.3f}  Recall={recall:.3f}  F1={f1:.3f}")
    print(f"Remaining docs in collection: {col.count_documents({})}")
    print(f"Saved: {csv_path}")


if __name__ == "__main__":
    main()
