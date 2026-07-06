from django.contrib import admin
from .models import Scan, Finding

admin.site.register(Scan)
admin.site.register(Finding)