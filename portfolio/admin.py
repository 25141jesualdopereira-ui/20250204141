from django.contrib import admin

from .models import (
    ContactMessage,
    Education,
    Experience,
    Profile,
    Project,
    Skill,
)

admin.site.register(Project)
admin.site.register(ContactMessage)
admin.site.register(Profile)
admin.site.register(Education)
admin.site.register(Skill)
admin.site.register(Experience)