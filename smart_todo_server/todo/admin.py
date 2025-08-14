from django.contrib import admin
from .models import Tasks, ContextEntries, Categories

# Register your models here.
admin.site.register(Tasks)
admin.site.register(ContextEntries)
admin.site.register(Categories)