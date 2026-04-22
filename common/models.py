from django.db import models
class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class BaseQuerySet(models.QuerySet):
    def delete(self,**kwargs):
        self.update(is_active=False)


class DeleteManager(models.Manager):
    def get_queryset(self):
        return BaseQuerySet( self.model).filter(is_active=True)


# Create your models here.
# class DeleteManager(models.Manager):
#     def get_queryset(self):
#         return super(DeleteManager, self).get_queryset().filter(is_active=True)
#
#

class DeletedModel(models.Model):
    is_active = models.BooleanField(default=True)
    objects=DeleteManager()
    all_objects = models.Manager()


    class Meta:
        abstract = True
