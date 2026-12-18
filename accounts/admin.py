from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (
            "プロフィール設定",
            {
                "fields": ("bio", "website", "avatar", "is_private"),
            },
        ),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "プロフィール設定",
            {
                "fields": ("bio", "website", "avatar", "is_private"),
            },
        ),
    )