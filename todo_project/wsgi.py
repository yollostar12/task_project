import os

from django.core.wsgi import get_wsgi_application

# Make the project's settings available before constructing the WSGI app.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "todo_project.settings")

# Application object imported by WSGI-compatible production servers.
application = get_wsgi_application()
