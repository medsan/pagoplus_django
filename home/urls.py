from django.urls import path
from . import views
from django.contrib import admin
from home import views
from django.urls import include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Páginas HTML
    path('', views.home, name='home'),
    path('login/', views.login_page, name='login_page'),
    path('register/', views.register_page, name='register_page'),

    # APIs
    path('api/v0/', include('home.api.v0.urls')),
]