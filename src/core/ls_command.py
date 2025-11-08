import logging
import os
from pathlib import Path
import datetime
import stat
from src.core.log_func import log_function
from src.common.config import LOGGING_CONFIG


@log_function(logging.getLogger("logger"))
def ls(flag, path)->None:
    """
    вывести список файлов и папок конкретной папки с полной информацией или только названия
    поддерживает флаг -l

    :param data: список из флага (data[0]), пути к папке, содержимое которой надо перечислить (data[1] - может быть пустым)
    :return: None
        
    """
    logger = logging.getLogger(__name__)
    logger.info(f"ls {flag} {path}")

    try:
        # без флага
        if flag == "":
            for name in os.listdir(path):
                print(name)
            logger.info(f"Listing: {path}")
            return

        # с флагом -l
        elif flag == "-l":
            p = Path(path)
            for entry in p.iterdir():
                stats = entry.stat()

                permissions = stat.filemode(stats.st_mode)
                size = stats.st_size
                mtime = datetime.datetime.fromtimestamp(stats.st_mtime).strftime("%b %d %H:%M")

                print(f"{permissions} {size} {mtime} {entry.name}")

            logger.info(f"Listing (long): {path}")
            return

    except FileNotFoundError:
        logger.error(f"Path '{path}' not found")

    except PermissionError:
        logger.error(f"No permission to access '{path}'")