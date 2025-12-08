"""
Django settings for obicare_project project.

For the full list of settings and their values, see
https://docs.djangoproject.com/en/5.2/ref/settings/
"""

import os
from pathlib import Path

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
# BASE_DIR is the root of your project: obi-care-charity-foundation-project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
# BEST PRACTICE: For true production, load this from an environment variable.
SECRET_KEY = 'django-insecure-t^juxksoc%f_3^z@!_lbok7svq8&f-lz)lj^xllm+#_zlhf-jg'

# SECURITY WARNING: DO NOT run with debug turned on in production!
# Setting DEBUG to False is mandatory for security on a live server.
DEBUG = False

# Ensure your PythonAnywhere hostname and new custom domains are listed here
ALLOWED_HOSTS = [
    'obicare.pythonanywhere.com',
    'www.obicare.org',    
    'obicare.org',    
]


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    # Must include 'django.contrib.staticfiles' for 'collectstatic' to work
    'django.contrib.staticfiles',    
    'django.contrib.messages',
    'django.contrib.humanize',
    # --- START SITEMAP ADDITION ---
    'django.contrib.sitemaps', # ADDED for Sitemaps Framework
    # --- END SITEMAP ADDITION ---
    'website',
    'ckeditor',
    'widget_tweaks',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'obicare_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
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

WSGI_APPLICATION = 'obicare_project.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

# USE_L10N is deprecated in modern Django versions, so it's safer to remove it.
# USE_L10N = True

USE_TZ = True


# --- SECURITY SETTINGS FOR PRODUCTION ---
# PythonAnywhere handles SSL redirect, but these cookie settings are vital:
SECURE_HSTS_SECONDS = 31536000  # Set to 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
X_FRAME_OPTIONS = 'DENY' # Prevents your site from being loaded in an iframe


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = '/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

# The directory where 'collectstatic' will place all static files for deployment.
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')


# Media files (User-uploaded content)
MEDIA_URL = '/media/'
# The directory where user-uploaded files (like images) will be stored.
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# =================================================================
# --- EMAIL CONFIGURATION FOR VOLUNTEER NOTIFICATIONS ---
# =================================================================

# 1. Backend: Use the SMTP backend for production
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'

# 2. SMTP Server Details (From go54mail.com settings)
EMAIL_HOST = 'smtp.go54mail.com'  
EMAIL_PORT = 587              
EMAIL_USE_TLS = True            # Corresponds to STARTTLS

# 3. Authentication Credentials (Reverted to Original Password, Sender Match is the Fix)
EMAIL_HOST_USER = 'info@obicare.org'  
EMAIL_HOST_PASSWORD = 'ObiCareFound1234@##Ut5' 

# 4. Default Sender Email (MUST MATCH EMAIL_HOST_USER)
# This is what the user sees as the sender.
DEFAULT_FROM_EMAIL = 'info@obicare.org'  # <--- FIX: Sender must match login user
SERVER_EMAIL = DEFAULT_FROM_EMAIL # Used for error reporting

# 5. Custom Setting for Notification Recipient
NOTIFICATION_EMAIL = 'info@obicare.org'

# =================================================================
