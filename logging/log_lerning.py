import logging

logging.basicConfig(
    level=logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    style = "%",
    datefmt="%H:%M:%S",
    # filename="log.log",
    # encoding="utf-8",
    # filemode="w"
)
logging.warning('This is a warning')
name = 'John'
logging.debug('{name=%s}', name)


logging.basicConfig(
    level=logging.DEBUG,
    format="{asctime} {levelname} {message}",
    style="{",
    datefmt="%H:%M:%S",
)

donuts = 5
guests = 0
try:
    donuts_per_guest = donuts // guests
except ZeroDivisionError:
    logging.exception("DonutCalculationError")
else:
    logging.info("Donuts per guest: %d", donuts_per_guest)


logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
file_handler = logging.FileHandler(
    filename='log.log',
    mode='w',
    encoding='utf-8'
)

file_formatter = logging.Formatter(
    fmt="%(asctime)s - %(levelname)s - %(message)s"
)
logger.addHandler(console_handler)
logger.addHandler(file_handler)
file_handler.setFormatter(file_formatter)


logger.debug('This is a debug message')
logger.info('This is an info message')
logger.warning('This is a warning message')
logger.error('This is an error message')
logger.critical('This is a critical message')
logger.handlers