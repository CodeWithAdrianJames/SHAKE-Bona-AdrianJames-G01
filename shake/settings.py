"""
Django settings for SHAKE (Structured Handling and Automated Knowledge Extraction).

Full Stack Django (Django Backend + Django Templates Frontend) configured with
automatic SQLite fallback for local development and optional PostgreSQL via DATABASE_URL.
"""

import os
import sys
from pathlib import Path

try:
    import dj_database_url
except ImportError:  # pragma: no cover - optional when running SQLite-only
    dj_database_url = None
from django.contrib.messages import constants as message_constants
from dotenv import load_dotenv

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from a local, untracked .env file (see .env.example).
load_dotenv(BASE_DIR / '.env')


# ==============================================================================
# Core Security Settings
# ==============================================================================

def env_bool(name: str, default: bool = False) -> bool:
    """Parse a boolean environment variable; unset or blank values use `default`."""
    raw = os.environ.get(name, '')
    if not raw.strip():
        return default
    return raw.strip().lower() in ('1', 'true', 'yes', 'on')


RUNNING_TESTS = len(sys.argv) > 1 and sys.argv[1] == 'test'

# PD3 hardening: DEBUG is opt-in. It is False unless `.env` (or the process
# environment) explicitly sets DEBUG=True, so a missing `.env` never exposes
# Django's technical error pages.
DEBUG = env_bool('DEBUG', default=False)

# SECRET_KEY comes only from the environment. No key is hardcoded in source:
# DEBUG and test runs fall back to a random per-process key (sessions reset on
# restart); any other run refuses to start without SECRET_KEY.
SECRET_KEY = (
    os.environ.get('SECRET_KEY', '').strip()
    or os.environ.get('DJANGO_SECRET_KEY', '').strip()
)
if not SECRET_KEY:
    if DEBUG or RUNNING_TESTS:
        from django.core.management.utils import get_random_secret_key

        SECRET_KEY = get_random_secret_key()
    else:
        from django.core.exceptions import ImproperlyConfigured

        raise ImproperlyConfigured(
            'SECRET_KEY is not set. Copy .env.example to .env and set SECRET_KEY '
            '(or set DEBUG=True for local development).'
        )

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get('ALLOWED_HOSTS', '127.0.0.1,localhost').split(',')
    if host.strip()
]

# Render sets RENDER_EXTERNAL_HOSTNAME (e.g. shake.onrender.com) on web services,
# so the public hostname is accepted without editing ALLOWED_HOSTS by hand.
RENDER_EXTERNAL_HOSTNAME = os.environ.get('RENDER_EXTERNAL_HOSTNAME', '').strip()
if RENDER_EXTERNAL_HOSTNAME and RENDER_EXTERNAL_HOSTNAME not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get('CSRF_TRUSTED_ORIGINS', '').split(',')
    if origin.strip()
]
if RENDER_EXTERNAL_HOSTNAME and f'https://{RENDER_EXTERNAL_HOSTNAME}' not in CSRF_TRUSTED_ORIGINS:
    CSRF_TRUSTED_ORIGINS.append(f'https://{RENDER_EXTERNAL_HOSTNAME}')


# ==============================================================================
# Application Definition
# ==============================================================================

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # SHAKE Apps
    'accounts',
    'dashboard',
    'contracts',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'shake.urls'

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

WSGI_APPLICATION = 'shake.wsgi.application'
ASGI_APPLICATION = 'shake.asgi.application'


# ==============================================================================
# Database Configuration — SQLite Default with Optional PostgreSQL (DATABASE_URL)
# ==============================================================================
# Supports:
#   1. PostgreSQL (Neon / Supabase / Local) when DATABASE_URL is non-empty, or
#   2. Local SQLite (BASE_DIR / 'db.sqlite3') when DATABASE_URL is unset or empty.

DATABASE_URL = os.environ.get('DATABASE_URL', '').strip()

if DATABASE_URL:
    if dj_database_url is None:
        raise ImportError(
            "dj-database-url is required when DATABASE_URL is configured. "
            "Install dependencies via `pip install -r requirements.txt`."
        )
    DATABASES = {
        'default': dj_database_url.parse(
            DATABASE_URL,
            conn_max_age=600,
            # Neon suspends idle compute; check persistent connections before
            # reuse so a cold-woken database never hands out a dead socket.
            conn_health_checks=True,
            ssl_require=env_bool('DB_SSL_REQUIRE', default=True),
        )
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }


# ==============================================================================
# Authentication & Password Validation
# ==============================================================================

AUTH_USER_MODEL = 'accounts.CustomUser'

# BR-01: users sign in with their unique email address (case-insensitive).
# EmailBackend falls back to username lookups for the Django admin site.
AUTHENTICATION_BACKENDS = ['accounts.backends.EmailBackend']

LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'login'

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


# ==============================================================================
# Internationalization
# ==============================================================================

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Manila'
USE_I18N = True
USE_TZ = True


# ==============================================================================
# Static & Media Files
# ==============================================================================

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static'] if (BASE_DIR / 'static').exists() else []
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# WhiteNoise serves the collected, hashed, and compressed static files from
# STATIC_ROOT when DEBUG is False (gunicorn on Render). Test runs keep plain
# storage so templates render `{% static %}` without a collectstatic manifest.
STORAGES = {
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },
    'staticfiles': {
        'BACKEND': (
            'django.contrib.staticfiles.storage.StaticFilesStorage'
            if RUNNING_TESTS
            else 'whitenoise.storage.CompressedManifestStaticFilesStorage'
        ),
    },
}

# Profile avatars under MEDIA_ROOT are only URL-addressable in DEBUG (see
# shake/urls.py). Otherwise CustomUser.avatar_url is empty and templates show
# the initials fallback instead of a broken image.
SHAKE_SERVE_PROFILE_PHOTOS = DEBUG


# ==============================================================================
# Email & Flash Messages (Bootstrap 5 Alert Mapping)
# ==============================================================================

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

MESSAGE_TAGS = {
    message_constants.DEBUG: 'secondary',
    message_constants.INFO: 'info',
    message_constants.SUCCESS: 'success',
    message_constants.WARNING: 'warning',
    message_constants.ERROR: 'danger',
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ==============================================================================
# Browser Security Headers & Cookies (PD3 hardening)
# ==============================================================================
# Explicit values (several match Django's defaults) so the security posture is
# visible here and cannot silently change. HTTPS-only cookie flags default on
# for production (DEBUG=False outside tests); set them to False in `.env` to
# try a DEBUG=False build over plain http://127.0.0.1.

# Render terminates TLS at its proxy and forwards X-Forwarded-Proto, so
# request.is_secure() reflects the visitor's HTTPS connection.
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_COOKIES_DEFAULT = not DEBUG and not RUNNING_TESTS

SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
CSRF_COOKIE_SAMESITE = 'Lax'
SESSION_COOKIE_SECURE = env_bool('SESSION_COOKIE_SECURE', default=SECURE_COOKIES_DEFAULT)
CSRF_COOKIE_SECURE = env_bool('CSRF_COOKIE_SECURE', default=SECURE_COOKIES_DEFAULT)
# Opt-in (Render already redirects HTTP to HTTPS at its edge) and never on
# during tests, where the test client speaks plain HTTP.
SECURE_SSL_REDIRECT = env_bool('SECURE_SSL_REDIRECT', default=False) and not RUNNING_TESTS
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = 'same-origin'
X_FRAME_OPTIONS = 'DENY'


# ==============================================================================
# Local Loopback REST API (F-11)
# ==============================================================================
# /api/v1/* only answers clients whose REMOTE_ADDR is a loopback address, even
# when runserver is bound to 0.0.0.0. Proxy headers (X-Forwarded-For) are never
# trusted. "testserver" is accepted only in DEBUG or under `manage.py test` so
# Django's test client can exercise the API; it is never a real socket address.

SHAKE_API_LOOPBACK_ONLY = True
SHAKE_API_LOOPBACK_ADDRESSES = ['127.0.0.1', '::1']
if DEBUG or RUNNING_TESTS:
    SHAKE_API_LOOPBACK_ADDRESSES.append('testserver')
