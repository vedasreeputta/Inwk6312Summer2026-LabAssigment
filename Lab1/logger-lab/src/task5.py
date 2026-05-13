import logging
import logging.config
import sys
logging.config.fileConfig('task5.conf')
logger = logging.getLogger('sampleLogger')
logger.debug('Debug message')
logger.info('Info message')
logger.warning('Warning message')
logger.error('Error message')
