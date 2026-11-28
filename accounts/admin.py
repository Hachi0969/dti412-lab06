from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'student_id', 'faculty', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('University Profile', {'fields': ('student_id', 'faculty')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('University Profile', {'fields': ('student_id', 'faculty')}),
    )
