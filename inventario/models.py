from django.db import models

# Create your models here.

class Producto(models.Model):
    idprod = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField() #🔥💯💯💯💯 aqui esta la magia 
