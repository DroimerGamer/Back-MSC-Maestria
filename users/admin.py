from django.contrib import admin
from django.db import models
from django import forms
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from users.models import User

# Register your models here.
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = (
        ('Información personal', {'fields': ('username', 'password', 'first_name', 'last_name', 'email')}),
        ('Permisos', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Tipo de usuario', {'fields': ('tipo',)}),
    )
    add_fieldsets = (
        ('Información personal', {
            'classes': ('wide',),
            'fields': (
            'username', 'password1', 'password2', 'first_name', 'last_name', 'email', 'is_active', 'is_staff',
            'is_superuser', 'groups', 'user_permissions', 'tipo'),
        }),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'tipo')

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        form.base_fields['tipo'].widget.choices = (
            ('administrador', 'Administrador'),
            ('doctor', 'Doctor'),
        )
        return form

