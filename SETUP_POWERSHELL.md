# PowerShell Setup

Run from the repo root.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest
python scripts\run_demo.py
```

Expected result:

- Tests pass
- Demo prints a case ID
- Evidence files are generated under evidence/
```
