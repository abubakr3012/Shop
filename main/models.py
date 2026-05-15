from django.db import models

class Category(models.Model):
    name=models.CharField(max_length=20)

    def __str__(self):
        return self.name

class Products(models.Model):
    name=models.CharField(max_length=20)
    price=models.IntegerField()
    image=models.ImageField(upload_to='products/')
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='categories')

    def __str__(self):
        return f'{self.name}:{self.category}'