import logging
import sys

def setup_logging(log_file="trading_bot.log"):
    """
    Centralized logging configuration.
    Outputs to both file (DEBUG) and stdout (INFO).
    """
    logger = logging.getLogger()
    if logger.hasHandlers():
        logger.handlers.clear()

    logger.setLevel(logging.DEBUG)
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    # File handler for deep debugging
    file_h = logging.FileHandler(log_file)
    file_h.setLevel(logging.DEBUG)
    file_h.setFormatter(formatter)

    # Stream handler for real-time console feedback
    stream_h = logging.StreamHandler(sys.stdout)
    stream_h.setLevel(logging.INFO)
    stream_h.setFormatter(formatter)

    logger.addHandler(file_h)
    logger.addHandler(stream_h)

    return logger
