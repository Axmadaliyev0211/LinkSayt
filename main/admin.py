from django.contrib import admin

from .models import LinkBio, Content

@admin.register(LinkBio)
class LinkBioAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'url')

@admin.register(Content)
class ContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'genres', 'views', 'is_active')
    list_filter = ('year', 'genres', 'is_active')
    search_fields = ('title', 'genres')
