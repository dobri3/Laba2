import logging
import os
from pathlib import Path
import shutil

from src.core.log_func import log_function


@log_function(logging.getLogger("logger"))
def rm(flag, path):
        logger = logging.getLogger(__name__)
        logger.info(f"rm {flag} {path}")

        remove_path = Path(path)

        if remove_path.is_file():
                os.remove(remove_path)
                print(f"File '{remove_path}' deleted")
                logger.info(f"File '{remove_path}' deleted")
                return
            
        if remove_path.is_dir():
                if flag == "-r":
                    if confirm_action(f"Do you want to delete this folder {remove_path}"):
                        logger.info("Request for user's confirmation")
                        shutil.rmtree(remove_path)
                        print(f"Directory '{remove_path}' deleted")
                        logger.info(f"Directory '{remove_path}' deleted")
                    else:
                        print("Operation cancelled")
                        logger.info("Operation cancelled")
                if is_protected_directory(remove_path):
                    print("Operation cancelled")
                    logger.info("Operation cancelled")
                else:
                    logger.error("Error: Use -r flag to delete directories")
                return


def is_protected_directory(path: Path) -> bool:
    """Check if path is a protected directory (root or home)"""
    try:
        abs_path = path.resolve()
        
        if abs_path == Path('/'):
            return True
        
        home_path = Path.home()
        if abs_path == home_path:
            return True
                
        return False
    except:
        return False

@log_function(logging.getLogger("logger"))
def confirm_action(message: str) -> bool:
    """Ask user for confirmation"""
    logger = logging.getLogger(__name__)

    response = input(f"{message} (y/n): ").strip().lower()
    logger.info(f"User's response: {response}")
    return response in ['y', 'yes']