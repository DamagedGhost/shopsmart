from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Producto
from .serializers import ProductoSerializer

# Peticiones REST para productos
@api_view(['GET'])
def lista_productos(request):
    productos = Producto.objects.all()
    serializer = ProductoSerializer(productos, many=True)
    return Response(serializer.data)

# Petición REST para crear un nuevo producto
# Simula la publicación de un evento EDA al crear un producto, lo que podría ser consumido por otros servicios interesados en este evento.
@api_view(['POST'])
def create_producto(request):
    serializer = ProductoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        
        # Simulación publicación de evento EDA
        evento = {
            "evento": "producto_creado",
            "data": serializer.data
        }
        print(f"[EVENT BROKER] Evento publicado: {evento}")
        
        # Respuesta con el producto creado y el evento publicado
        return Response({
            "mensaje": "Producto creado exitosamente",
            "producto": serializer.data,
            "evento_publicado": evento
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def eliminar_producto(request, pk):
    try:
        producto = Producto.objects.get(pk=pk)
    except Producto.DoesNotExist:
        return Response({"error": "Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'DELETE':
        producto.delete()
        return Response({"mensaje": "Producto eliminado correctamente"}, status=status.HTTP_204_NO_CONTENT)
