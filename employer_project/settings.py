import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# IMPORTANT: Replace with a secure key in production!
SECRET_KEY = 'django-insecure-your-secret-key-goes-here'

# Production-ready
DEBUG = False

# ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'testserver']
ALLOWED_HOSTS = ['127.0.0.1', '20.220.40.123', 'localhost','0.0.0.0','10.0.0.6','192.168.1.20','98.70.40.242','10.0.0.6','facedinterview.com','www.facedinterview.com','vm.facedinterview.com','135.235.193.247',]
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# Disable referer checking to prevent SSL referer errors
SECURE_REFERRER_POLICY = None

# Django-based compiler using Docker containers (no external service needed)

CSRF_TRUSTED_ORIGINS = [
    'https://facedinterview.com',
    'https://vm.facedinterview.com',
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
    'assessment',
    'rest_framework',
    'channels',

]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # WhiteNoise must be right after SecurityMiddleware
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
ASGI_APPLICATION = 'employer_project.asgi.application'

# Channel layers configuration
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            "hosts": [('127.0.0.1', 6379)],
            "capacity": 1500,  # Maximum number of messages to store
            "expiry": 10,      # Message expiry time in seconds
        },
    },
}

# Database configuration (MSSQL)
DATABASES = {
    'default': {
        'ENGINE': 'mssql',
        'NAME': 'fdi-dev-db',
        'USER': 'fdi-dev-db',
        'PASSWORD': 'Sql@1126',
        'HOST': 'fdi-dev-db.database.windows.net',
        'PORT': '1433',
        'OPTIONS': {
            'driver': 'ODBC Driver 18 for SQL Server',
        }
    }
}
 
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': 'postgres',
#         'USER': 'postgres',
#         'PASSWORD': '12345',
#         'HOST': 'localhost',
#         'PORT': '5432',  # Default PostgreSQL port
#     }
# }

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / 'staticfiles'

# WhiteNoise configuration for static file serving
STATICFILES_STORAGE = 'whitenoise.storage.CompressedStaticFilesStorage'

# Additional WhiteNoise settings for ASGI
WHITENOISE_USE_FINDERS = True
WHITENOISE_AUTOREFRESH = True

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

# Logging configuration
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': 'django.log',
            'formatter': 'verbose',
        },
        'console': {
            'level': 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}