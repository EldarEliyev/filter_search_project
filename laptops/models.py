from django.db import models


class Laptop(models.Model):
    brand = models.CharField(max_length=100)
    model_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    ram = models.PositiveIntegerField()
    is_gaming = models.BooleanField(default=False)

    def __str__(self):
        return self.brand
    
    