from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=30)
    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

class Medicine(models.Model):
    name = models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.FloatField()
    quantity = models.IntegerField()
    expiry_date = models.DateField()
    description = models.TextField()

    def __str__(self):
        return self.name
