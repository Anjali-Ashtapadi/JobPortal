from django.contrib import admin
from users.models import User
from jobs.models import Job
from companies.models import Company
from applications.models import Application
# Register your models here.
admin.site.register(User)
admin.site.register(Job)
admin.site.register(Company)
admin.site.register(Application)