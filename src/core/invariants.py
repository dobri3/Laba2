import logging
from pathlib import Path
from src.core.router import router
from src.core.log_func import log_function

import os

@log_function(logging.getLogger("logger"))
def invariant_validation(command, flag, cur_path, dest_path):
    curpath = Path(cur_path)
    destpath = Path(dest_path)
    logger = logging.getLogger(__name__)


    try:
        if command not in ["ls", "cat", "cp", "cd", "mv", "rm", "zip", "unzip", "tar", "untar"]:
            logger.error(f"Unknown command {command}")
            return

        if flag not in ["-r", "-l", ""]:
            logger.error(f"Unknown flag {flag}")
            return

            
        # проверка на существование curpath и на разрешения
        if not curpath.exists() and cur_path!=".":
            logger.error(f"{curpath} does not exist")
            return
        if not os.access(str(curpath), os.R_OK):
                logger.error(f"Read permission denied for {curpath}")
                return
        if not os.access(str(curpath), os.W_OK):
                logger.error(f"write permission denied for {curpath}")
                return
        

        # здесь мы не выдаем ошибки, если нет путя назначения, ведь существуют функции, которые его не требуют
        if destpath.exists():
            if not os.access(str(destpath), os.R_OK):
                logger.error(f"Read permission denied for {destpath}")
                return
            if not os.access(str(destpath), os.W_OK):
                logger.error(f"write permission denied for {destpath}")
                return


        return router(command, flag, cur_path, dest_path)

    except OSError as e:
            logger.error(f"OSError: {e}")
            return