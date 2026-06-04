# from django.contrib.auth.models import User
from django.conf import settings
from django.db import models


from common.models import BaseModel, DeletedModel

class Status(models.Model):
    choices = None
    PUBLISHED = 'PUBLISHED'
    DRAFT = 'DRAFT'

class ProductsAdmin(BaseModel,DeletedModel):
    first_name= models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_date = models.DateField()
    # is_active = models.BooleanField(default=True)
    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    class Meta:
        db_table = 'products_admin'
        ordering = ['-birth_date']

class Products(DeletedModel, BaseModel):
    name = models.CharField(max_length=205)
    category = models.CharField(max_length=205)
    description = models.TextField()
    price = models.FloatField()
    praduct_admin = models.ManyToManyField(ProductsAdmin, related_name='products')
    status=models.CharField(max_length=20,choices=Status.choices,default=Status.DRAFT)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    # is_active = models.BooleanField(default=True)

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


# Create your models here.
