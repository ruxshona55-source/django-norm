from django.db import models

class ProductsAdmin(models.Model):

    fors_name= models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_date = models.DateField()
    class Meta:
        db_table = 'products_admin'
        ordering = ['-birth_date']

class Products(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=200)
    praduct_admin=models.ManyToManyField(ProductsAdmin,related_name='products')
    description = models.TextField()
    price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    class Meta:
        db_table = 'products'
        ordering = ['-created_at']

# crud modellarini yozish postgres
"""
crud modellarini yozish postgres
py code->orm->sqlga ogirilb cursor.excute()(database ga yoziladi)
python manage.py shell

"""
#

# Create your models here.
