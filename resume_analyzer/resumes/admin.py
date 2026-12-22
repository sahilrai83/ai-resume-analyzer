from django.contrib import admin
from .models import Resume


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ("original_name", "user", "uploaded_at")
    exclude = ("file",)
    search_fields = ("original_name", "user__username")
