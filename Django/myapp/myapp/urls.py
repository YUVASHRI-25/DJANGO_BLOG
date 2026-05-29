from django.contrib import admin
from django.urls import path, include

from blog import views

urlpatterns = [
    path('', views.index, name='home'),
    path('blog/', include('blog.urls')),
    path('post/detail/', views.detail, name='detail'),
    path("admin/", admin.site.urls),
]
