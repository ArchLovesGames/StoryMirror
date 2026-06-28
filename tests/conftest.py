import os
from pathlib import Path

TEST_DATA_DIR = Path("/tmp/storymirror-test-data")
TEST_DATA_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("STORYMIRROR_DATA_DIR", str(TEST_DATA_DIR))
