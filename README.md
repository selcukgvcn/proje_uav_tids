# UAV Telemetry IDS (UAV-TIDS)

Passive IDS for MAVLink telemetry. Learns baseline packet rate and detects telemetry blackout (link/RF loss).

## Folders
- `src/` IDS source
- `scripts/` telemetry simulator helpers
- `docs/` documentation

## Quick Run (Kali)
### 1) Create venv
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
