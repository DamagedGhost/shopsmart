"""
URL configuration for shopsmart project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path

# URL patterns para el proyecto, incluyendo la ruta para el panel de administración y las rutas del módulo de inventario.
# aka endpoints de la API REST para el módulo de inventario.
# si se agregan más módulos, se pueden incluir sus URLs aquí de manera similar a como se hizo con el módulo de inventario.
urlpatterns = [
    path('admin/', admin.site.urls),
    path ('api/', include('inventario.urls')),
]
