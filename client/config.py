import os
import sys

import django


TOKEN = '7900996370:AAFCN9kpttmMv4Kz3BAE-2oPyoPMgFbHDmo'

PARENT_PACKAGE = '..'
APP_PACKAGE = 'core'
PARENT_DIR = os.path.dirname(os.path.dirname(__file__))
APP_DIR = os.path.join(PARENT_DIR, APP_PACKAGE)

sys.path.append(APP_DIR)
sys.path.append(PARENT_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()
    