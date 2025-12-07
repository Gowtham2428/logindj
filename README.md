# Simple Login & Registration System

A secure web application built with Django that allows users to sign up, log in, and log out using session-based authentication. The system stores user data securely in a MySQL database and provides a clean, responsive user interface using Bootstrap.

## 🛠️ Technology Stack

- **Frontend**: HTML, CSS, Bootstrap 5
- **Backend**: Python - Django Framework
- **Database**: MySQL
- **Authentication**: Django session-based authentication

## 📌 Features

- ✅ User Registration (Signup) with validation
- ✅ User Login with authentication
- ✅ User Logout with session destruction
- ✅ Secure password hashing (Django's built-in)
- ✅ Responsive UI using Bootstrap
- ✅ Session management
- ✅ User dashboard

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- MySQL Server
- pip (Python package manager)

### Step 1: Clone or Download the Project

```bash
cd logindj
```

### Step 2: Create Virtual Environment (Recommended)

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: If you encounter issues installing `mysqlclient`, you can use `PyMySQL` as an alternative:

```bash
pip install PyMySQL
```

Then add this to your `login_system/__init__.py`:
```python
import pymysql
pymysql.install_as_MySQLdb()
```

### Step 4: Configure MySQL Database

1. Create a MySQL database:
```sql
CREATE DATABASE login_system_db;
```

2. Update database settings in `login_system/settings.py` if needed:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'login_system_db',
        'USER': 'root',           # Your MySQL username
        'PASSWORD': '',           # Your MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### Step 5: Run Migrations

```bash
python manage.py migrate
```

### Step 6: Create Superuser (Optional - for admin access)

```bash
python manage.py createsuperuser
```

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 📁 Project Structure

```
login_system/
│── login_system/        # Main project folder
│   ├── settings.py      # Django settings
│   ├── urls.py          # Main URL configuration
│   └── ...
│── accounts/            # App for authentication
│   ├── templates/
│   │   └── accounts/
│   │       ├── base.html
│   │       ├── login.html
│   │       ├── signup.html
│   │       └── dashboard.html
│   ├── views.py         # View functions
│   ├── urls.py          # App URL configuration
│   └── ...
│── manage.py
│── requirements.txt
│── README.md
│── PYTHONANYWHERE_DEPLOYMENT.md
│── wsgi_pythonanywhere.py
│── .gitignore
```

## 🎯 Usage

1. **Sign Up**: Navigate to `/accounts/signup/` to create a new account
2. **Log In**: Navigate to `/accounts/login/` to log in with your credentials
3. **Dashboard**: After login, you'll be redirected to `/accounts/dashboard/`
4. **Log Out**: Click the logout button in the dashboard

## 🔒 Security Features

- Passwords are automatically hashed using Django's PBKDF2 algorithm
- Session-based authentication
- CSRF protection enabled
- Password validation (minimum 8 characters)
- Secure password storage in database

## 🌐 Deployment to PythonAnywhere

This project is configured for easy deployment to PythonAnywhere. The settings automatically detect when running on PythonAnywhere and adjust accordingly.

### Quick Deployment Steps:

1. **Upload your code** to PythonAnywhere (via Git or Files tab)
2. **Set up virtual environment** and install dependencies
3. **Create database** in PythonAnywhere Databases tab
4. **Update WSGI file** with content from `wsgi_pythonanywhere.py`
5. **Run migrations**: `python manage.py migrate`
6. **Collect static files**: `python manage.py collectstatic`
7. **Reload your web app**

For detailed step-by-step instructions, see **[PYTHONANYWHERE_DEPLOYMENT.md](PYTHONANYWHERE_DEPLOYMENT.md)**

### Key Features for PythonAnywhere:

- ✅ Automatic environment detection
- ✅ PyMySQL support (easier installation)
- ✅ Static files configuration
- ✅ Database configuration ready
- ✅ Production-ready settings

## 📝 Notes

- The default database configuration uses MySQL. Make sure MySQL is running before starting the server.
- Settings automatically detect PythonAnywhere environment
- For production, update `SECRET_KEY` and set `DEBUG = False` in `settings.py`
- `ALLOWED_HOSTS` is automatically configured for PythonAnywhere

## 🐛 Troubleshooting

### MySQL Connection Issues

If you encounter MySQL connection errors:
1. Ensure MySQL server is running
2. Verify database credentials in `settings.py`
3. Check if the database exists: `CREATE DATABASE login_system_db;`

### mysqlclient Installation Issues

If `mysqlclient` fails to install on Windows:
- Use `PyMySQL` instead (see Step 3 above)
- Or install MySQL Connector/C from MySQL website

## 📄 License

This project is open source and available for educational purposes.

