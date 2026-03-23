import logging
from pytz import timezone
from datetime import datetime

def timetz(*args):
    return datetime.now(tz).timetuple()

tz = timezone('America/Sao_Paulo')

logging.Formatter.converter = timetz
logging.basicConfig(
    format='%(asctime)s %(levelname)-8s %(message)s',
    level=logging.INFO,
    datefmt='%Y-%m-%d %H:%M:%S')

logger = logging.getLogger()
