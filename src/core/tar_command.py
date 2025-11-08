import os
import tarfile
from pathlib import Path
import logging
from src.core.log_func import log_function

@log_function(logging.getLogger("logger"))
def validation_tar(directory_path, archive_name):
    logger = logging.getLogger(__name__)

    dir_path = Path(directory_path)
    archive_path = Path(archive_name)
        
    if not dir_path.is_dir():
            logger.error(f"Error: '{directory_path}' is not a directory")
            return
        
    current_dir = Path.cwd()
    future_arch = current_dir / archive_name

    if future_arch.exists():
            logger.error(f"Error: {future_arch} already exists")
            return
        
    if not archive_name.lower().endswith(('.tgz')):
            logger.error(f"Error: Archive name must end with .tgz")
            return
        
    return True

@log_function(logging.getLogger("logger"))
def validation_untar(archive_name):
    logger = logging.getLogger(__name__)

    archive_path = Path(archive_name)
        
    if not archive_name.lower().endswith(('.tgz')):
            logger.error(f"Error: '{archive_name}' must be a tgz archive")
            return

    return True

@log_function(logging.getLogger("logger"))
def tar(directory_path, archive_name):
    """
    Create tar.gz archive from directory
    Usage: tar directory_path archive_name.tar.gz
    """

    if validation_tar(directory_path, archive_name):
         
        logger = logging.getLogger(__name__)
        logger.info(f"tar {directory_path} {archive_name}")
        
            
        with tarfile.open(archive_name, 'w:gz') as tar:
                tar.add(directory_path, arcname=os.path.basename(directory_path))
            
        success_msg = f"Created archive '{archive_name}' from '{directory_path}'"
        print(success_msg)
        logger.info(success_msg)



@log_function(logging.getLogger("logger"))
def untar(archive_name):
    """
    Extract tar.gz archive to directory
    Usage: untar archive_name.tar.gz
    """
    if validation_untar(archive_name):

        logger = logging.getLogger(__name__)
        logger.info(f"untar {archive_name}")

        try:

            with tarfile.open(archive_name, 'r:gz') as tar:
                tar.extractall()
            
            success_msg = f"Extracted '{archive_name}'"
            print(success_msg)
            logger.info(success_msg)

        except tarfile.ReadError:
            logger.error(f"Error: '{archive_name}' is not a valid tgz archive")
