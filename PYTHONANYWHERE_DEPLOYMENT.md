# PythonAnywhere Deployment Guide

## Prerequisites
- PythonAnywhere account (free tier is ok)
- A MySQL database created in the PythonAnywhere **Databases** tab
- Your project uploaded (Git clone or Files tab upload)

## 1) Create virtual environment & install deps
```bash
cd /home/your_username/your-project-directory
python3.10 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install --user -r requirements.txt
```

## 2) Environment variables (recommended)
Set these in the **Web** tab → WSGI file (or via `bashrc`):
```python
import os
os.environ['DJANGO_SETTINGS_MODULE'] = 'login_system.settings'
os.environ['PYTHONANYWHERE_DOMAIN'] = 'your_username.pythonanywhere.com'
os.environ['SECRET_KEY'] = 'generate-a-strong-secret-key'
os.environ['DB_NAME'] = 'your_username$login_system_db'
os.environ['DB_USER'] = 'your_username'
os.environ['DB_PASSWORD'] = 'your_db_password'
os.environ['DB_HOST'] = 'your_username.mysql.pythonanywhere-services.com'
```

## 3) Database migrations
```bash
source venv/bin/activate
python manage.py migrate
python manage.py createsuperuser  # optional
```

## 4) Collect static files
```bash
source venv/bin/activate
python manage.py collectstatic --noinput
```

## 5) Configure WSGI
In the **Web** tab, open the WSGI config file and replace its contents with the template from `wsgi_pythonanywhere.py` (edit `your_username` and paths).

## 6) Static files mapping (Web tab)
- URL: `/static/`
- Directory: `/home/your_username/your-project-directory/staticfiles`

## 7) Reload and test
- Click **Reload** in the Web tab.
- Visit `https://your_username.pythonanywhere.com`

## Troubleshooting
- Check **Error log** and **Server log** in the Web tab.
- Ensure `ALLOWED_HOSTS` includes your domain (settings already read `PYTHONANYWHERE_DOMAIN`).
- Verify env vars are set and `DEBUG` is False on PythonAnywhere.

