from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # include task app routes
    path('api/tasks/', include('tasks.urls')),
]
