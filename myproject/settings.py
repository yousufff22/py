MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'MIDDLEWARE',
    ...
]

import os
ALLOWED_HOSTS = ['*']

STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATIC_URL = '/static/'
