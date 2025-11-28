from django.contrib import admin
from django.urls import path, include
from inventario.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),                 # raíz = home
    path('', include('inventario.urls')),        # rutas de la app
]
