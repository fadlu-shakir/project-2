from django.db import models

# Create your models here.
class Report(models.Model):
    title=models.CharField(max_length=200)
    description=models.CharField(max_length=1000)
    created_at=models.DateTimeField(auto_now_add=True)
    author=models.CharField(max_length=100)
    report_image=models.ImageField(upload_to="Report_images",null=True)