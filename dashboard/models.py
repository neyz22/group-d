from django.db import models
from django.utils import timezone


# Create your models here.
class  Item(models.Model):
    image = models.ImageField(upload_to='items/', null=True, blank=True)
    title = models.CharField(max_length=20)
    description = models.TextField()
    category = models.CharField(max_length=10)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    date = models.DateField(default=timezone.now)
    def __str__(self):
        return self.title

class Product(models.Model):
    name = models.CharField(max_length=20)
    price = models.IntegerField()
    expirydate = models.DateField()

    def __str__(self):
        return self.name