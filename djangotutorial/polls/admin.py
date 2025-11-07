from django.contrib import admin
from .models import Choice, Question  # Question əlavə etdik

admin.site.register(Choice)
admin.site.register(Question)