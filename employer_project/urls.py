from django.conf import settings
from django.contrib import admin
from django.urls import path, include
from assessment.views import assessment_start_querytoken
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.views.generic.base import RedirectView

# Import test view
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from test_static_view import test_static_view

urlpatterns = [
    path('admin/', admin.site.urls),
    # Favicon handling to prevent 404 errors
    path('favicon.ico', RedirectView.as_view(url=settings.STATIC_URL + 'favicon.ico', permanent=True)),
    # Candidate links go through delegating handler (supports both employer and assessment tokens)
    path('start-assessment/', assessment_start_querytoken, name='root_start_assessment'),
    path('', include('employer_app.urls')),
    path('assessment/', include('assessment.urls')),
    path('test-static/', test_static_view, name='test_static'),
    path('cache_busting_test.html', test_static_view, name='cache_busting_test'),
]

# Add static file serving for both DEBUG and production
urlpatterns += staticfiles_urlpatterns()

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    # Add media files serving if MEDIA_URL and MEDIA_ROOT are defined
    if hasattr(settings, 'MEDIA_URL') and hasattr(settings, 'MEDIA_ROOT'):
        urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)