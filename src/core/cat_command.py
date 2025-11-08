import logging
from pathlib import Path

from src.core.log_func import log_function

@log_function(logging.getLogger("logger"))
def validation_cat(path_to_file):
    """
    Валидация ввода для команды cat

    :param data: список из пути к назначению (data[0])
    :return: None or 1
        
    """
    logger = logging.getLogger(__name__)

    file_path = Path(path_to_file)
        
    # файл должен быть файлом
    if not file_path.is_file():
            logger.error(f"Error: '{path_to_file}' is a directory, not a file")
            return
    
    return 1

@log_function(logging.getLogger("logger"))
def cat(path_to_file)->None:
    """
    Прочитать и вывести пользователю указанный файл

    :param data: список из пути к назначению (data[0])
    :return: None
        
    """
    if validation_cat(path_to_file):
        logger = logging.getLogger(__name__)
        logger.info(f"cat {path_to_file}")

        try:
            file_path = Path(path_to_file)
            
            # чтение файла в разных кодировках
            content = file_path.read_text(encoding="utf-8", errors="replace")
            print(content)
            logger.info(f"Reading file {path_to_file}")
                
        except IOError as e:
            logger.error(f"Error: Input/output error while reading '{path_to_file}': {e}")




