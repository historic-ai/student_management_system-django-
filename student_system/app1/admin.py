from django.contrib import admin
from .models import Student
# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display=('name','age','course','email')
    search_fields=('name',)

admin.site.register(Student,StudentAdmin)