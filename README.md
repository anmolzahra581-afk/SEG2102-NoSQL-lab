# SEG2102-NoSQL-lab
Local MongoDB anomaly detection (`IsolationForest`) and backup/recovery drill for SEG2102.

## Environment
- Python 3.13 (`pymongo 4.20.3`, `pandas 3.1.2`, `scikit-learn 1.10.0`, `matplotlib 3.11.2`)
- MongoDB Server 9.0.9 (local Windows service on `localhost:27017`)
- MongoDB Database Tools 100.20.1 (`mongodump` / `mongorestore`)

## Run Commands
```powershell
py -3.13 -m pip install -r requirements.txt
py -3.13 run_experiment.py
py -3.13 make_chart.py
```
## Results
- Anomaly detection: Precision = 0.667, Recall = 0.667, F1 = 0.667, 450 remaining documents (`outputs/metrics_log.csv`, `outputs/fig_anomaly_windows.png`).
- Recovery drill: `mongorestore --drop` restored 450 documents (0 failures) in RTO = 0.6916062 s (691.6062 ms) from a post-burst `dump_baseline` snapshot.
- Note: The `dump_baseline/` BSON backup directory is kept local and omitted from this repository.
