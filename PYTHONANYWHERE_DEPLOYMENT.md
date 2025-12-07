# PythonAnywhere Deployment Guide

This guide will help you deploy the Login & Registration System to PythonAnywhere.

## 📋 Prerequisites

1. A PythonAnywhere account (free tier available)
2. Your project code uploaded to PythonAnywhere

## 🚀 Step-by-Step Deployment

### Step 1: Upload Your Project

1. **Option A: Using Git (Recommended)**
   - Push your code to GitHub/GitLab
   - In PythonAnywhere, open a Bash console
   - Clone your repository:
     ```bash
     git clone https://github.com/yourusername/your-repo.git
     ```

   **Option B: Using Files Tab**
   - Go to the Files tab in PythonAnywhere
   - Upload your project files

### Step 2: Set Up Virtual Environment

1. Open a **Bash console** in PythonAnywhere
2. Navigate to your project directory:
   ```bash
   cd ~/your-project-directory
   ```
3. Create a virtual environment:
   ```bash
   python3.10 -m venv venv
   # or python3.9 -m venv venv (depending on your PythonAnywhere plan)
   ```
4. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```
5. Install dependencies:
   ```bash
   pip install --user -r requirements.txt
   ```

### Step 3: Configure Database

1. Go to the **Databases** tab in PythonAnywhere
2. Click **"Create a new database"** or use an existing one
3. Note your database credentials:
   - Database name: `your_username$database_name`
   - Username: `your_username`
   - Password: (the one you set)
   - Host: `your_username.mysql.pythonanywhere-services.com`

4. Update `login_system/settings.py` with your database credentials:
   ```python
   # The settings.py already detects PythonAnywhere automatically
   # But you can manually set environment variables or update the database config
   ```

   Or set environment variables in your WSGI file (see Step 5)

### Step 4: Run Migrations

In the Bash console (with venv activated):
```bash
python manage.py migrate
python manage.py createsuperuser  # Optional: create admin user
```

### Step 5: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 6: Configure WSGI File

1. Go to the **Web** tab in PythonAnywhere
2. Click **"Add a new web app"** (if you don't have one)
3. Choose **"Manual configuration"** and select your Python version
4. Click on the **WSGI configuration file** link
5. Replace the content with the provided `wsgi.py` configuration (see below)

**WSGI Configuration:**
```python
import os
import sys

# Add your project directory to the path
path = '/home/your_username/your-project-directory'
if path not in sys.path:
    sys.path.insert(0, path)

# Set environment variables for database (optional, or update settings.py directly)
os.environ['DJANGO_SETTINGS_MODULE'] = 'login_system.settings'
os.environ['PYTHONANYWHERE_DOMAIN'] = 'your_username.pythonanywhere.com'

# Optional: Set database credentials via environment variables
# os.environ['DB_NAME'] = 'your_username$login_system_db'
# os.environ['DB_USER'] = 'your_username'
# os.environ['DB_PASSWORD'] = 'your_password'
# os.environ['DB_HOST'] = 'your_username.mysql.pythonanywhere-services.com'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

**Important:** Replace `your_username` and `your-project-directory` with your actual values!

### Step 7: Configure Static Files

1. In the **Web** tab, scroll down to **Static files**
2. Add a static files mapping:
   - **URL:** `/static/`
   - **Directory:** `/home/your_username/your-project-directory/staticfiles`

### Step 8: Update Settings (if needed)

If the automatic detection doesn't work, you can manually update `login_system/settings.py`:

```python
# In the DATABASES section, replace with your actual credentials:
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'your_username$login_system_db',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'your_username.mysql.pythonanywhere-services.com',
        'PORT': '3306',
    }
}
```

### Step 9: Reload Your Web App

1. Go to the **Web** tab
2. Click the green **"Reload"** button

### Step 10: Test Your Application

Visit your website: `https://your_username.pythonanywhere.com`

## 🔧 Troubleshooting

### Common Issues

1. **Import Errors**
   - Make sure your virtual environment is activated
   - Check that all dependencies are installed: `pip list`

2. **Database Connection Errors**
   - Verify database credentials in settings.py
   - Ensure database is created in PythonAnywhere Databases tab
   - Check that your database host is correct

3. **Static Files Not Loading**
   - Run `python manage.py collectstatic`
   - Verify static files mapping in Web tab
   - Check that STATIC_ROOT is set correctly

4. **500 Internal Server Error**
   - Check the Error log in the Web tab
   - Verify ALLOWED_HOSTS includes your domain
   - Ensure DEBUG is set to False on PythonAnywhere

5. **Module Not Found**
   - Make sure your project path is correct in WSGI file
   - Verify that `login_system` is in your Python path

### Viewing Logs

- **Error log:** Web tab → Error log
- **Server log:** Web tab → Server log

## 📝 Notes

- Free accounts have limited database storage (5MB)
- Free accounts can only have one web app
- Free accounts have limited CPU time
- Consider upgrading for production use

## 🔒 Security Reminders

- Never commit your `settings.py` with real passwords to Git
- Use environment variables for sensitive data
- Keep `DEBUG = False` in production
- Use a strong `SECRET_KEY` (generate a new one for production)

## ✅ Post-Deployment Checklist

- [ ] Database migrations run successfully
- [ ] Static files collected
- [ ] Admin user created (optional)
- [ ] Test signup functionality
- [ ] Test login functionality
- [ ] Test logout functionality
- [ ] Verify static files are loading
- [ ] Check error logs for any issues

## 🎉 You're Done!

Your application should now be live on PythonAnywhere!

