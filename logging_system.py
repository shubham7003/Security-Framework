"""Logging system for the framework"""
import logging
import os
from config import LOGGING_ENABLED, LOG_FILES

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

loggers = {}

def get_logger(log_type="general"):
    """Get or create logger for log type"""
    if log_type not in loggers:
        log_file = os.path.join(LOG_DIR, LOG_FILES.get(log_type, "security_logs.log"))
        logger = logging.getLogger(log_type)
        logger.setLevel(logging.INFO)
        
        if not logger.hasHandlers():
            handler = logging.FileHandler(log_file)
            handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
            logger.addHandler(handler)
        
        loggers[log_type] = logger
    
    return loggers[log_type]

def log_event(level, message, log_type="general"):
    """Log an event"""
    if not LOGGING_ENABLED:
        return
    
    logger = get_logger(log_type)
    
    if level == "info":
        logger.info(message)
    elif level == "warning":
        logger.warning(message)
    elif level == "error":
        logger.error(message)
    elif level == "critical":
        logger.critical(message)
