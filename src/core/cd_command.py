import logging
import os
from pathlib import Path

from src.core.log_func import log_function


@log_function(logging.getLogger("logger"))
def cd(target_dir) -> None:
    """
    Изменить текущуб директорию

    :param data: список из пути к назначению (data[0])
    :return: None
        
    """

    logger = logging.getLogger(__name__)
    logger.info(f"cd {target_dir}")

    # текущая директория
    current_dir = Path.cwd()
    print(f"Current dir: {current_dir}")
    logger.info(f"Current dir: {current_dir}")

    try:
        # определение ~
        if target_dir == "~" or target_dir == "":
            home_directory = os.path.expanduser("~")
            os.chdir(home_directory)

        # изменение стекущей директории
        else:
            os.chdir(target_dir)

        # вывод пользователю
        changed_dir = Path.cwd()
        print(f"Changed to dir: {changed_dir}")
        logger.info(f"Changed to dir: {changed_dir}")

    except FileNotFoundError:
        logger.error(f"Error: Зath '{target_dir}' does not exist.")
