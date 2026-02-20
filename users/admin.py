# users/admin.py
from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'user', 'age', 'gender', 'blood_group', 'emergency_contact_phone')
    search_fields = ('full_name', 'user__username', 'user__email')
