"""Central paths and settings. Everything else imports from here."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"          # zipped bhavcopies exactly as downloaded
DB_PATH = DATA_DIR / "optlab.duckdb"

# NSE changed its F&O bhavcopy format on 8 July 2024 (old "fo...bhav.csv" -> new UDiFF).
UDIFF_START = "2024-07-08"

# Only NIFTY index options + futures for now. Add BANKNIFTY etc. later.
SYMBOLS = ["NIFTY"]
