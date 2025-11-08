import os
import zipfile
from pathlib import Path
import logging
from src.core.log_func import log_function

@log_function(logging.getLogger("logger"))
def validation_zip_cmd(directory_path, archive_name):
    logger = logging.getLogger(__name__)

    if archive_name=="":
            logger.error(f"Error: write a new path to an archive or a name of it")
            return 
    
    dir_path = Path(directory_path)
    archive_path = Path(archive_name)
        
    if not dir_path.is_dir():
            logger.error(f"Error: '{directory_path}' is not a directory")
            return 
    
        
    current_dir = Path.cwd()
    future_arch = current_dir/archive_name
    future_arch = Path(future_arch)

    if future_arch.exists():
            logger.error(f"Error: {future_arch} already exists")
            return 
        
    if not os.access(archive_path.parent if archive_path.parent.exists() else Path.cwd(), os.W_OK):
            logger.error(f"Error: Write permission denied for '{archive_name}'")
            return 
    return True

@log_function(logging.getLogger("logger"))
def validation_unzip(archive_name):
    logger = logging.getLogger(__name__)

    archive_path = Path(archive_name)

        
    if (not archive_name.lower().endswith('.zip')) and (not archive_path.is_dir()):
            logger.error(f"Error: '{archive_name}' must must be a zip-archive")
            return 

    if not os.access(Path.cwd(), os.W_OK):
            logger.error(f"Error: Write permission denied in current directory {Path.cwd()}")
            return 
    return True
     
@log_function(logging.getLogger("logger"))
def zip_cmd(directory_path, archive_name):
    """
    Create zip archive from directory
    Usage: zip directory_path archive_name.zip
    """

    if validation_zip_cmd(directory_path, archive_name):

        logger = logging.getLogger(__name__)
        logger.info(f"zip {directory_path} {archive_name}")
        
        try:
            dir_path = Path(directory_path)
            # archive_path = Path(archive_name)
            
            
            # current_dir = Path.cwd()
            # future_arch = current_dir/archive_name

            
            with zipfile.ZipFile(archive_name, 'w') as zipf:
                for root, dirs, files in os.walk(dir_path):
                    for file in files:
                        file_path = Path(root) / file
                        relative_path = file_path.relative_to(dir_path.parent if dir_path.parent != dir_path else dir_path)
                        zipf.write(file_path, relative_path)

            
            success_msg = f"Created archive '{archive_name}' from '{directory_path}'"
            print(success_msg)
            logger.info(success_msg)
            
        except PermissionError:
            logger.error(f"Permission denied: {PermissionError}")


@log_function(logging.getLogger("logger"))
def unzip(archive_name):
    """
    Create unzipped directory from archive
    Usage: unzip archive_name
    """

    if validation_unzip(archive_name):
    
        logger = logging.getLogger(__name__)
        logger.info(f"unzip {archive_name}")

        try:
            with zipfile.ZipFile(archive_name, "r") as myzip:
                myzip.extractall()

            success_msg = f"Extracted '{archive_name}'"
            print(success_msg)
            logger.info(success_msg)



        except PermissionError:
            logger.error(f"Permission denied: {PermissionError}")