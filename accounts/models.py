from django.db import models
# from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser
from django.db import models
class UserRoll(models.TextChoices):
    POSTER = 'poster'
    MODERATOR = 'moderator'
class User(AbstractUser):
    role=models.CharField(max_length=20,choices=UserRoll.choices,default=UserRoll.POSTER)
    email = models.EmailField(max_length=50,unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELD = ['username']
    class Meta:
        db_table = 'users'

# Create your models here.
