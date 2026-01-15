from django.db import models
from users.models import User
# Create your models here.

class Company(models.Model):
  user          = models.OneToOneField(User,on_delete=models.CASCADE)
  company_name  = models.CharField(max_length=100)
  location      = models.CharField(max_length=100)
  description   = models.TextField()

  class Meta:
    verbose_name_plural = 'Companies'