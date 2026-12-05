from django.contrib import admin
from .models import Department, Employee, Course, TrainingRecord

admin.site.register(Department)
admin.site.register(Employee)
admin.site.register(Course)
admin.site.register(TrainingRecord)