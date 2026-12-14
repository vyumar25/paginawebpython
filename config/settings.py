import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# ==============================================================================
# 2. CONFIGURACIONES BÁSICAS DE SEGURIDAD
# ==============================================================================
# La SECRET_KEY viene de una variable de entorno que configurarás en Railway.
# En local, si no defines la variable, usa un valor por defecto solo para desarrollo.
SECRET_KEY = os.environ.get(
    'SECRET_KEY',
    'django-insecure-solo-para-desarrollo-local-cambia-esto'
)

# DEBUG será False en Railway (lo controlas con la variable de entorno DEBUG=False)
DEBUG = os.environ.get('DEBUG', 'True').lower() in ('true', '1', 'yes')

# Permite localhost en local y dominios de Railway (o los que indiques en ALLOWED_HOSTS)
ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get(
        'ALLOWED_HOSTS',
        'localhost,127.0.0.1,.up.railway.app'
    ).split(',')
    if host.strip()
]

# ==============================================================================
# 3. APLICACIONES E INYECCIÓN DE TU APP 'PAGES'
# ==============================================================================
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'pages',  # Tu aplicación interna dedicada a las vistas/páginas
    'django.contrib.sites',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Justo después de SecurityMiddleware
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'
WSGI_APPLICATION = 'config.wsgi.application'

# ==============================================================================
# 4. PLANTILLAS (TEMPLATES)
# ==============================================================================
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

# ==============================================================================
# 5. BASE DE DATOS
# ==============================================================================
# No usas base de datos activamente, así que se deja SQLite por defecto.
# En Railway el sistema de archivos no es persistente entre despliegues.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ==============================================================================
# 6. VALIDACIÓN DE CONTRASEÑAS
# ==============================================================================
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ==============================================================================
# 7. IDIOMA Y ZONA HORARIA
# ==============================================================================
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# ==============================================================================
# 8. ARCHIVOS ESTÁTICOS (CSS, JS, IMÁGENES)
# ==============================================================================
STATIC_URL = 'static/'
STATICFILES_DIRS = (
    [BASE_DIR / 'static'] if (BASE_DIR / 'static').exists() else []
)
STATIC_ROOT = BASE_DIR / 'staticfiles'

STORAGES = {
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },
    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage',
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
