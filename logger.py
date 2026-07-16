import logging
import os

# Create Logs folder if it doesn't exist
os.makedirs("Logs", exist_ok=True)

logging.basicConfig(
    filename="Logs/automation_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


def write_log(message):
    logging.info(message)