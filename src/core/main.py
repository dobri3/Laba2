
import logging
from src.common.config import LOGGING_CONFIG
from src.core import log_func
from src.core.constants import EXIT_COMMANDS
from src.core.parser import parse_input


logger = logging.getLogger("logger")

def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """
    logging.config.dictConfig(LOGGING_CONFIG)
    logger = logging.getLogger(__name__)

    logger.info(f"The programme started")

    print("Exit with 'e', 'q', 'exit' or 'quit'")
    try:
        user_input= input()
        while user_input not in EXIT_COMMANDS:
            
            parse_input(user_input)
            user_input=input()
        logger.info(f"The programme ended with input {user_input}")
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
    
    

if __name__ == "__main__":
    main()
