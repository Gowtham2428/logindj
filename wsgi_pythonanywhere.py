"""
WSGI configuration template for PythonAnywhere.
Copy this content into your PythonAnywhere WSGI config file and
replace 'your_username' and paths with real values.
"""

import os
import sys

# Path to your project root
PROJECT_ROOT = '/home/your_username/your-project-directory'
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Django settings
os.environ['DJANGO_SETTINGS_MODULE'] = 'login_system.settings'
os.environ['PYTHONANYWHERE_DOMAIN'] = 'your_username.pythonanywhere.com'

# Database credentials (edit with your real values or set in the Web tab)
os.environ['DB_NAME'] = 'your_username$login_system_db'
os.environ['DB_USER'] = 'your_username'
os.environ['DB_PASSWORD'] = 'your_db_password'
os.environ['DB_HOST'] = 'your_username.mysql.pythonanywhere-services.com'

# Production secret key (use a strong, unique value)
os.environ['SECRET_KEY'] = 'replace-with-strong-secret-key'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

