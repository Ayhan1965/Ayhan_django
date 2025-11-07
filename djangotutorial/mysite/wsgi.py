import os
from django.core.wsgi import get_wsgi_application

# 'mysite.settings' yerinə öz layihə qovluğunun adını yaz
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')

application = get_wsgi_application()
