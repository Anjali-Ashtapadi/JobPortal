from django.db import models
from companies.models import Company
# Create your models here.


class Job(models.Model):
  company      = models.ForeignKey(Company,on_delete=models.CASCADE)
  title        = models.CharField(max_length=100)
  description  = models.TextField()
  location     = models.CharField(max_length=100)
  salary       = models.IntegerField()
  job_type     = models.CharField(max_length=50)