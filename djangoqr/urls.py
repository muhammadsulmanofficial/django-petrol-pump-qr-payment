from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('qr/', include('scanner.urls')),
]

# Serve media files during development
# DEVELOPMENT ONLY: Media files ko browser mein dikhane ke liye.
# Django khud media files serve nahi karta. Isliye hum static() helper use karte hain
# jo /media/ wali requests ko MEDIA_ROOT folder se file utha kar bhej deta hai.
# NOTE: Yeh sirf DEBUG=True (development) mein kaam karta hai.
# Production mein yeh hata do - wahan Nginx/Apache media serve karta hai.

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)