# PythonAnywhere Deployment Checklist

Use this checklist when deploying to PythonAnywhere.

## Pre-Deployment

- [ ] Code is committed to Git (or ready to upload)
- [ ] All dependencies are in `requirements.txt`
- [ ] Database credentials are ready (or will be set via environment variables)

## PythonAnywhere Setup

### 1. Upload Code
- [ ] Code uploaded to PythonAnywhere (via Git or Files tab)
- [ ] Project is in: `/home/your_username/your-project-directory`

### 2. Virtual Environment
- [ ] Virtual environment created: `python3.10 -m venv venv`
- [ ] Virtual environment activated: `source venv/bin/activate`
- [ ] Dependencies installed: `pip install --user -r requirements.txt`

### 3. Database Setup
- [ ] Database created in PythonAnywhere Databases tab
- [ ] Database credentials noted:
  - [ ] Database name: `your_username$database_name`
  - [ ] Username: `your_username`
  - [ ] Password: `your_password`
  - [ ] Host: `your_username.mysql.pythonanywhere-services.com`

### 4. WSGI Configuration
- [ ] Web app created in Web tab
- [ ] WSGI file updated with content from `wsgi_pythonanywhere.py`
- [ ] Replaced `your_username` and `your-project-directory` in WSGI file
- [ ] Database credentials set in WSGI file (or environment variables)

### 5. Static Files
- [ ] Static files mapping added in Web tab:
  - URL: `/static/`
  - Directory: `/home/your_username/your-project-directory/staticfiles`

### 6. Django Setup
- [ ] Migrations run: `python manage.py migrate`
- [ ] Static files collected: `python manage.py collectstatic --noinput`
- [ ] Superuser created (optional): `python manage.py createsuperuser`

### 7. Final Steps
- [ ] Web app reloaded (click green Reload button)
- [ ] Website tested: `https://your_username.pythonanywhere.com`
- [ ] Signup functionality tested
- [ ] Login functionality tested
- [ ] Logout functionality tested
- [ ] Static files loading correctly
- [ ] Error log checked (no errors)

## Troubleshooting

If something doesn't work:
- [ ] Check Error log in Web tab
- [ ] Check Server log in Web tab
- [ ] Verify database credentials
- [ ] Verify static files path
- [ ] Verify ALLOWED_HOSTS includes your domain
- [ ] Check that DEBUG is False on PythonAnywhere

## Security

- [ ] SECRET_KEY is set (via environment variable or in settings)
- [ ] DEBUG is False on PythonAnywhere
- [ ] Database password is secure
- [ ] No sensitive data in Git repository

## ✅ Deployment Complete!

Your app should now be live at: `https://your_username.pythonanywhere.com`

