"""Django settings for todo_project (PostgreSQL-backed Todo application)."""
import os
from pathlib import Path

# The project root is used to locate templates and other project-level assets.
BASE_DIR = Path(__file__).resolve().parent.parent

# Read deployment-specific values from the environment so secrets and host
# settings do not need to be hard-coded into the application source.
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-change-me-in-production")
DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")

# Django's built-in apps provide administration, authentication, sessions,
# messages, static-file handling, and the task application itself.
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "tasks",
]

# Middleware runs on incoming requests and outgoing responses. In particular,
# CSRF and clickjacking protections help secure browser-submitted requests.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Route incoming URLs through the project's root URL configuration.
ROOT_URLCONF = "todo_project.urls"

# Templates can use the shared templates/ directory as well as templates
# packaged inside installed apps. Context processors provide common page data.
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# WSGI is used by conventional synchronous Python web servers.
WSGI_APPLICATION = "todo_project.wsgi.application"

# PostgreSQL connection. Environment variables allow different credentials and
# hosts to be used in development, testing, and deployment.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("POSTGRES_DB", "todo_db"),
        "USER": os.environ.get("POSTGRES_USER", "todo_user"),
        "PASSWORD": os.environ["POSTGRES_PASSWORD"],
        "HOST": os.environ.get("POSTGRES_HOST", "localhost"),
        "PORT": os.environ.get("POSTGRES_PORT", "5432"),
    }
}

# Apply Django's standard password-quality checks to authentication flows.
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Use UTC-aware datetimes and standard English translations throughout the app.
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"

# Use a large integer primary key for models unless they choose another type.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
