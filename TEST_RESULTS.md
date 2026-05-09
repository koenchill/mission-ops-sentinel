# Test Results

Command run:

```bash
pytest -q
python scripts/run_demo.py
```

Result:

- 10 tests passed
- Demo pipeline completed
- Evidence artifacts generated under evidence/
- No live Azure services required

Validated areas:

- Framework Mapping Agent maps findings to NIST and MITRE
- Cost collector normalizes Azure cost export data
- Budget thresholds trigger the correct actions
- Cost anomaly feature engineering runs
- Spend RCA artifact generation works
- Security RCA artifact generation works
- Token cost tracking works
- Cost per incident calculation works
