# assessment_project/urls.py

from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    path('admin/', admin.site.urls),
    # Favicon handling to prevent 404 errors
    path('favicon.ico', RedirectView.as_view(url=settings.STATIC_URL + 'favicon.ico', permanent=True)),
    # Include the URLs from our 'assessment' app
    path('', include('assessment.urls')),
]

# Ensure static files (including favicon) are served
urlpatterns += staticfiles_urlpatterns()

# During development, also serve from collected static root if present
if settings.DEBUG:
    try:
        from pathlib import Path
        # Prefer STATICFILES_DIRS (source) if defined; fallback to STATIC_ROOT (collected)
        document_root = settings.STATICFILES_DIRS[0] if getattr(settings, 'STATICFILES_DIRS', None) else settings.STATIC_ROOT
        if document_root:
            urlpatterns += static(settings.STATIC_URL, document_root=document_root)
    except Exception:
        # Safe fallback without breaking URLConf
        urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
