from django.contrib import admin
from .models import Crop, Disease


@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ("name", "scientific_name")


@admin.register(Disease)
class DiseaseAdmin(admin.ModelAdmin):
    list_display = ("name", "crop")
    list_filter = ("crop",)
    search_fields = ("name", "symptoms")