"""
Main URL configuration for complaint_system project.
Yahan sabhi URLs ko configure karte hain.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Test UI - Simple HTML interface for testing (root URL)
    path('', include('complaints.urls_ui')),
    
    # Admin panel - Django ka built-in admin
    path('admin/', admin.site.urls),
    
    # API URLs - hamari complaints app ke URLs
    path('api/', include('complaints.urls')),
]

# Media files serve karne ke liye (development only)
# Production mein yeh web server (nginx/apache) handle karega
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

