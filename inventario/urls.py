from django.urls import path
from .views import lista_productos, detalle_producto

urlpatterns = [
    path('productos/', lista_productos, name='productos-lista'),
    path('productos/<int:pk>/', detalle_producto, name='productos-detalle'),
]
