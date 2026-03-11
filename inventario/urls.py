from django.urls import path
from . import views

# URL patterns para el módulo de inventario, incluyendo rutas para listar productos y crear nuevos productos.
# (aka endpoints de la API REST)
urlpatterns = [
    path('productos/', views.lista_productos, name='lista_productos'),
    path('productos/create/', views.create_producto, name='create_producto'),
    path('productos/delete/<int:pk>/', views.eliminar_producto, name='eliminar_producto'),
]

