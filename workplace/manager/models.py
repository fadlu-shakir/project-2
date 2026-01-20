from django.db import models

# Create your models here.
class Employee(models.Model):
    ename=models.CharField(max_length=100)
    eage=models.IntegerField()
    eaddress=models.CharField(max_length=500)
    ephone=models.CharField(max_length=12)

class Works(models.Model):
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=400)
    last_date=models.CharField()
    status=models.CharField(max_length=120,default="NOT COMPLETED")