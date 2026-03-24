import logging
import os
from datetime import datetime

def setup_logger():
    os.makedirs("logs", exist_ok=True)

    log_file = f"logs/app_{datetime.now().strftime('%Y-%m-%d')}.log"

    logger = logging.getLogger("app_logger")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.FileHandler(log_file, encoding="utf-8")  # 🔥 FIX
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger