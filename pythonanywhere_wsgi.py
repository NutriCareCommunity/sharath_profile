# +++++++++++ DJANGO +++++++++++
# Copy and paste this into your PythonAnywhere WSGI configuration file
# (accessible from the Web tab -> WSGI configuration file link).
# Replace 'yourusername' and 'sharath_profile-main' with your actual paths.

import os
import sys
from dotenv import load_dotenv

project_home = '/home/yourusername/sharath_profile-main'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Load environment variables from .env in project_home
load_dotenv(os.path.join(project_home, '.env'))

os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
