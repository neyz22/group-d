from django.db import models

# Create your models here.
class  Item(models.Model):
    image = models.ImageField(upload_to='items/')
    title = models.CharField(max_length=20)
    description = models.TextField()
    category = models.CharField(max_length=10)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    date = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.title

class Product(models.Model):
    name = models.CharField(max_length=20)
    price = models.IntegerField()
    expirydate = models.DateField()

    def __str__(self):
        return self.name