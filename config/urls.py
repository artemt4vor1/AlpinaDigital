from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('bots.auth_urls')),
    path('api/v1/', include('bots.urls')),
]


from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('bots.auth_urls')),
    path('api/v1/', include('bots.urls')),
]