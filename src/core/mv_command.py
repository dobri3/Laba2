import os
import shutil
from pathlib import Path
import logging
from src.core.log_func import log_function
from src.common.config import LOGGING_CONFIG

@log_function(logging.getLogger("logger"))
def mv(source, destination):
    logging.config.dictConfig(LOGGING_CONFIG)
    logger = logging.getLogger(__name__)

    if destination=="" or source ==".":
        logger.error(f"Error: Please specify both source {source} and destination {destination} for mv command")
        return

    
    logger.info(f"mv {source} {destination}")
    
    try:
        source_path = Path(source)
        dest_path = Path(destination)
        
        source_is_dir = False

        if source_path.is_dir():
            source_is_dir=True
        
        if dest_path.exists():
            if dest_path.is_dir():
                final_dest = dest_path / source_path.name
                if final_dest.exists():
                    logger.error(f"Error: '{destination}' already exists in {dest_path}")
                    return 
            else:
                final_dest = dest_path
                if final_dest.exists():
                    logger.error(f"Error: '{destination}' already exists in {dest_path}")
                
        else:
            final_dest = dest_path
        
        shutil.move(str(source_path), str(final_dest))
        
        if source_is_dir:
            success_msg = f"Moved directory '{source}' to '{final_dest}'"
        else:
            success_msg = f"Moved file '{source}' to '{final_dest}'"
        
        print(success_msg)
        logger.info(success_msg)
        
    except PermissionError as e:
        logger.error(f"Error: Permission denied - {e}")