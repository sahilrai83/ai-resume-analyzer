from django.contrib import admin
from .models import Job, Skill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "aliases")
    list_filter = ("category",)
    search_fields = ("name",)


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "company", "location")
    search_fields = ("title", "company")
    filter_horizontal = ("required_skills",)
