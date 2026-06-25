from django.contrib import admin
from .models import Resume, Education, Experience, Skill

class EducationInline(admin.TabularInline):
    model = Education
    extra = 0

class ExperienceInline(admin.TabularInline):
    model = Experience
    extra = 0

class SkillInline(admin.TabularInline):
    model = Skill
    extra = 0

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ['resume_title', 'user', 'created_at', 'last_updated']
    list_filter = ['user']
    search_fields = ['resume_title', 'user__username']
    inlines = [EducationInline, ExperienceInline, SkillInline]

admin.site.register(Education)
admin.site.register(Experience)
admin.site.register(Skill)
