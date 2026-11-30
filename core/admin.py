from django.contrib import admin
from .models import Profile, Project, Skill, Certification, Achievement, Education

admin.site.site_header = "Portfolio Admin"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not Profile.objects.exists()


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "order")
    list_editable = ("order",)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category")
    list_filter = ("category",)


admin.site.register(Certification)
admin.site.register(Achievement)
admin.site.register(Education)