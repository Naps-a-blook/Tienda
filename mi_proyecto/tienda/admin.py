from django.contrib import admin
from .models import Producto

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'disponible', 'fecha_creacion')

admin.site.register(Producto, ProductoAdmin)
