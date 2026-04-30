from django.contrib.auth.models import User
from django.db import models


from common.models import BaseModel


class Transaction(BaseModel):
    from_user = models.ForeignKey(User, related_name='from_user',on_delete=models.CASCADE)
    to_user = models.ForeignKey(User, related_name='to_user',on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    class Meta:
        db_table = 'transactions'


# Create your models here.
