from django.contrib import admin
from .models import Interview
# Register your models here.
# admin.site.register(Interview)
@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    readonly_fields = ("access_token",)