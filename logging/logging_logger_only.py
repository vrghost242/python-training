import logging

logger = logging.getLogger(__name__)
logger.setLevel("DEBUG")

# Let's create our handlers
console_handler = logging.StreamHandler()
file_handler = logging.FileHandler(
    filename='log.log',
    mode='w',
    encoding='utf-8'
)

#Lets set the format
file_handler.setLevel("INFO")
console_handler.setLevel("DEBUG")
file_formatter = logging.Formatter(
    fmt="{asctime} - {levelname:22s} - {message}",
    style="{"
)
console_formatter = logging.Formatter(
    fmt="{asctime} - {levelname} - {message}",
    style="{"
)
file_handler.setFormatter(file_formatter)
console_handler.setFormatter(console_formatter)

#And we add them and set the level
logger.addHandler(console_handler)
logger.addHandler(file_handler)



logger.warning('This is a warning')
logger.debug('This is a debug message')