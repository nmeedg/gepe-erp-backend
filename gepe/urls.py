from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from django.conf import settings
from django.conf.urls.static import static

API_PREFIX = "api"


urlpatterns = [
    path('admin/', admin.site.urls),
    path(f'{API_PREFIX}/auth/', include('myauth.urls')),
    path(f'{API_PREFIX}/finance/', include('finance.urls')),
    path(f'{API_PREFIX}/schema/', SpectacularAPIView.as_view(), name='schema'),
    path(f'{API_PREFIX}/docs/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path(f'{API_PREFIX}/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)