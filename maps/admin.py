from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("place_name", "author", "rating", "created")
    list_filter = ("rating", "created")
    search_fields = ("place_name", "author", "text")
