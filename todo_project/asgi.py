import os

from django.core.asgi import get_asgi_application

# Make the project's settings available before constructing the ASGI app.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "todo_project.settings")

# Application object imported by ASGI-compatible servers.
application = get_asgi_application()
