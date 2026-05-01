from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('authentication.urls')),
    path('api/programs/', include('programs.urls')),
    path('api/applications/', include('applications.urls')),
    path('api/submissions/', include('submissions.urls')),
]