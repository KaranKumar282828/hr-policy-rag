"""Step 0: shared logger used by every other step.

Every module in this  app asks this file for a logger intsead of
setting up its own. That way all logs (from document loading to the
final answer) end up in one place, in one consistent format.
"""


import logging
import os
from datetime import datetime


LOGS_DIR = "logs"


# One log file per run, named with the time the run started.
_now = datetime.now()
_run_day = _now.strftime("%Y-%m-%d")
_run_started_at = _now.strftime("%H%M%S")

RUN_DIR = os.path.join(LOGS_DIR, _run_day)
os.makedirs(RUN_DIR, exist_ok=True)

RUN_LOG_FILE = os.path.join(RUN_DIR, f"run_{_run_started_at}.log")



logging. basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler(RUN_LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)