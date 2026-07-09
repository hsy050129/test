from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'gender', 'age', 'class_name', 'phone')
    search_fields = ('name', 'class_name', 'phone')
    list_filter = ('gender', 'class_name')
