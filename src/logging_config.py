import logging

try:
    import colorlog
except ModuleNotFoundError:
    colorlog = None

def setup_logging():

    # logger setzen
    logger = logging.getLogger()

    # logger Level setzen
    logger.setLevel(logging.INFO)

    # Log-Ausgabe in die Konsole
    console_handler = logging.StreamHandler()

    # Logging format -> Fotmatter
    if colorlog is not None:
        formater = colorlog.ColoredFormatter(
            "%(log_color)s - %(levelname)s - %(filename)s - %(message)s ",
            log_colors={
                "DEBUG": "cyan",
                "INFO": "green",
                "WARNING": "yellow",
                "ERROR": "red",
                "CRITICAL": "bold_red",
            },
        )
    else:
        formater = logging.Formatter(
            "%(levelname)s - %(filename)s - %(message)s"
        )

    # Format an handler übergeben
    console_handler.setFormatter(formater)

    # Handler an logger setzen
    logger.addHandler(console_handler)
