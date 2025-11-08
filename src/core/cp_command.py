import logging
import os
import shutil
from pathlib import Path

from src.core.log_func import log_function
from src.common.config import LOGGING_CONFIG

@log_function(logging.getLogger("logger"))
def cp(flag, source, destination)->None:
    """
    Копирование файла или директории из источника в назначение
    поддерживает рекурсивное копирование -r

    :param data: список из флага (data[0]), пути к источнику 
    и путь к назначению (имя файла - переименование, 
    путь до папки - копирование без изменения имени) через пробел (data[1])
    :return: None
        
    """

    logger = logging.getLogger(__name__)
    logger.info(f"cp {flag} {source} {destination}")

    # по дефолту копирование не рекурсивное
    recursive = False

    # рекурсивное копирование при введении флага
    if flag == "-r":
        recursive = True

    

    if destination == "":
         logger.error("Error: missing destination")
         return

    source_path = Path(source)
    dest_path = Path(destination)

        # для файла
    if source_path.is_file():
            try:
                if dest_path.is_dir():
                    final_dest = dest_path / source_path.name
                else:
                    final_dest = dest_path

                shutil.copy2(source_path, final_dest)
                print(f"Copied '{source}' to '{final_dest}'")
                logger.info(f"Copied '{source}' to '{destination}'")

            except IsADirectoryError:
                shutil.copy2(source_path, dest_path / source_path.name)
                print(f"Copied '{source}' to '{destination}/{source_path.name}'")
                logger.info(f"Copied '{source}' to '{destination}/{source_path.name}'")

        # для директории
    elif source_path.is_dir():

            if not recursive:
                # не был введен флаг
                logger.error(f"Error: '{source}' is a directory. Use -r for recursive copy")
                return

            # проверка конечного пути на окончательное определение финального пути
            if dest_path.is_dir():
                final_dest = dest_path / source_path.name
            else:
                final_dest = dest_path

            try:
                shutil.copytree(source_path, final_dest, dirs_exist_ok=True)
                print(f"Copied directory '{source}' to '{final_dest}'")
                logger.info(f"Copied directory '{source}' to '{final_dest}'")

            except FileExistsError:
                logger.error(
                    f"Error: Destination '{final_dest}' already exists and is not a directory"
                )
