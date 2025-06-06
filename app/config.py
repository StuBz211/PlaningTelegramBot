import os


TOKEN = os.environ.get('TOKEN')
DB_URL = os.environ.get('DB_URL')

REMINDER_INTERVAL = int(os.environ.get('REMINDER_INTERVAL', default=5))