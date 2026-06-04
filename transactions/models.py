from django.conf import settings
from django.db import models


from common.models import BaseModel


class Transaction(models.Model):
    from_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='sent_transactions'
    )

    to_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='received_transactions'
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    class Meta:
        db_table = 'transactions'


# Create your models here.
