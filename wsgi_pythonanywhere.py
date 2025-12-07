"""
WSGI configuration for PythonAnywhere deployment
Copy this content to your PythonAnywhere WSGI configuration file
"""

import os
import sys

# Add your project directory to the path
# REPLACE 'your_username' and 'your-project-directory' with your actual values
path = '/home/your_username/your-project-directory'
if path not in sys.path:
    sys.path.insert(0, path)

# Set environment variables
os.environ['DJANGO_SETTINGS_MODULE'] = 'login_system.settings'
os.environ['PYTHONANYWHERE_DOMAIN'] = 'your_username.pythonanywhere.com'

# Optional: Set database credentials via environment variables
# Uncomment and fill in your actual database credentials:
# os.environ['DB_NAME'] = 'your_username$login_system_db'
# os.environ['DB_USER'] = 'your_username'
# os.environ['DB_PASSWORD'] = 'your_password'
# os.environ['DB_HOST'] = 'your_username.mysql.pythonanywhere-services.com'

# Optional: Set a custom SECRET_KEY for production
# os.environ['SECRET_KEY'] = 'your-secret-key-here'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

