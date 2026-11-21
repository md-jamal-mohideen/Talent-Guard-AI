from pathlib import Path

PROJECT_PATH = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_PATH /'Data'/'Raw'

ARTIFACTS_PATH = PROJECT_PATH /'artifacts'

CHARTS_PATH = ARTIFACTS_PATH/'charts'

REPORTS_PATH = ARTIFACTS_PATH/'reports'

MODEL_PATH = ARTIFACTS_PATH/'models'
