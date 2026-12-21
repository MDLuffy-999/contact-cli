import logging
from pathlib import Path
LOG_FILE = Path(__file__).resolve().parents[2] / "data" / "app.log"
def setup_logging(verbose=False, log_file=LOG_FILE):
    """Настроить логгер пакета: консоль (INFO/DEBUG) и файл (DEBUG)."""
    logger = logging.getLogger("contactcli")
    logger.setLevel(logging.DEBUG)
    for handler in logger.handlers[:]:
        handler.close()
        logger.removeHandler(handler)
    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
        "%Y-%m-%d %H:%M:%S",
    )
    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG if verbose else logging.INFO)
    Path(log_file).parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    for handler in (console, file_handler):
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger