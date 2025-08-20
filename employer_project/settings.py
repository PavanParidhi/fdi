import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# IMPORTANT: Replace with a secure key in production!
SECRET_KEY = 'django-insecure-your-secret-key-goes-here'

# Production-ready
DEBUG = True

# ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'testserver']
ALLOWED_HOSTS = []

CSRF_TRUSTED_ORIGINS = [
    'https://facedinterview.com',
    'https://www.facedinterview.com',
    'http://57.159.24.3',
]

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'employer_app',
    'rest_framework',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'employer_app.middleware.NoCacheMiddleware',   
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'employer_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'employer_project.wsgi.application'

# Database configuration (MSSQL)
# DATABASES = {
#     'default': {
#         'ENGINE': 'mssql',
#         'NAME': 'fdi-dev-db',
#         'USER': 'fdi-dev-db',
#         'PASSWORD': 'Sql@1126',
#         'HOST': 'fdi-dev-db.database.windows.net',
#         'PORT': '1433',
#         'OPTIONS': {
#             'driver': 'ODBC Driver 18 for SQL Server',
#         },
#     }
# }
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'FDI2',
        'USER': 'postgres',
        'PASSWORD': '12345',
        'HOST': 'localhost',
        'PORT': '5432',  # Default PostgreSQL port
    }
}

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / 'staticfiles'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# --- Email Configuration ---
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'python.nexnoratech@gmail.com'
EMAIL_HOST_PASSWORD = 'aazm gwze vplo kehg'
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER

# Optional: Email verification
def verified_callback(user):
    user.is_active = True
    user.is_verified = True
    user.save()

EMAIL_VERIFIED_CALLBACK = verified_callback
EMAIL_FROM_ADDRESS = 'python.nexnoratech@gmail.com'
EMAIL_MAIL_SUBJECT = 'Verify your email'
EMAIL_PAGE_TEMPLATE = 'email_verification.html'
EMAIL_PAGE_DOMAIN = 'http://localhost:8000'
