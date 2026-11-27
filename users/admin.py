from django.contrib import admin
from .models import User,Job,Application

# Register your models here.
# Username=admin
# email=admin8439@gmail.com
# password=job@8439
admin.site.register(User)
admin.site.register(Job)
@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display=("applicant","job","status","applied_at")
# admin.site.register(Application)
