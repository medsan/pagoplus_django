from django.urls import path
from . import views
from django.contrib import admin
from home import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),  # já deve existir
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]