from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = DjangoUserAdmin.fieldsets + (
        ('Verso', {'fields': ('role','phone','address','lat','lng')}),
    )
    list_display = ('username','email','role','is_staff','is_active')
    list_filter = ('role','is_staff','is_active')
