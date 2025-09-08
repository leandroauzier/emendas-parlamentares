import logging
from logging.handlers import RotatingFileHandler
import os

# Pasta de logs (garante que exista)
LOG_DIR = os.path.join(os.getcwd(), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# Caminho do arquivo
LOG_FILE = os.path.join(LOG_DIR, "etl.log")

# Configuração do logger
logger = logging.getLogger("etl_logger")
logger.setLevel(logging.INFO)

# Handler para arquivo (rotações automáticas, 5 MB cada, até 5 arquivos)
file_handler = RotatingFileHandler(LOG_FILE, maxBytes=5*1024*1024, backupCount=5)
file_handler.setLevel(logging.INFO)

# Handler para console
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# Formato das mensagens
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Adiciona os handlers
logger.addHandler(file_handler)
logger.addHandler(console_handler)
