"""
Logging configuration
"""
import logging
import sys
from pathlib import Path

def setup_logging():
    """Setup structured logging"""
    log_format = '%(asctime)s -%(name)s -%(levelname)s - %(message)s'

    logging.basicConfig(
        level=logging.INFO
        format=log_format,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('dyson_swarm.log')
        ]
    )

    return logging.getLogger(__name__)