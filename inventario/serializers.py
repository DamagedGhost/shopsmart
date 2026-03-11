from rest_framework import serializers
from .models import Producto

# Serializer: convierte los objetos de la base de datos en formatos que pueden ser fácilmente convertidos a JSON, XML, etc.
# para ser enviados a través de la API. También se encarga de validar los datos entrantes antes de guardarlos en la base de datos.
class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = '__all__'