from django.urls import path, include

urlpatterns = [
    path('app/', include('home.api.v0.app.urls')),
    path('web/', include('home.api.v0.web.urls')),
]
