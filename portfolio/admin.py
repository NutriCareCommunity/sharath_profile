from django.contrib import admin
from .models import Profile, Skill, Project, Education, Certification, ContactMessage

admin.site.site_header = "Portfolio Content Manager"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage your public portfolio"

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Identity", {"fields": ("name", "headline", "availability", "location")}),
        ("About", {"fields": ("intro", "about")}),
        ("Contact and links", {"fields": ("email", "linkedin_url", "github_url", "resume_url")}),
    )
    def has_add_permission(self, request):
        return not Profile.objects.exists()

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "sort_order")
    list_editable = ("featured", "sort_order")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "summary", "technologies")

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "sort_order")
    list_editable = ("category", "sort_order")
    list_filter = ("category",)

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "period", "sort_order")
    list_editable = ("sort_order",)

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("name", "issuer", "status", "sort_order")
    list_editable = ("status", "sort_order")

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
