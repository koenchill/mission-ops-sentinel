# Cost Anomaly Detection

MissionOps Sentinel runs two spend anomaly checks.

1. Isolation Forest for multivariate anomalies.
2. Rolling z-score for single service spikes.

Engineered features include daily spend delta, token spend ratio, agent call frequency, service concentration, and deployment recency.
