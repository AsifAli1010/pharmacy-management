from django.db import models

# Create your models here.
class medicine(models.Model):
    product_name = models.CharField(max_length=100)
    produced_by = models.CharField(max_length=100)
    manufacture_date = models.DateField()
    price = models.DecimalField(max_digits=10,decimal_places=2)


def __str__(self):
    return self.product_name
