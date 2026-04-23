from django.contrib import admin

from .models import Products,ProductsAdmin
# admin.site.register(Products)
# admin.site.register(ProductsAdmin)

@admin.register(Products)
class Products(admin.ModelAdmin):
    list_display = ('name','description')

@admin.register(ProductsAdmin)
class ProductsAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name')

# admin.site.register(Products)
# admin.site.register(ProductsAdmin)
# Register your models here.
# Adminkaga chiqarish