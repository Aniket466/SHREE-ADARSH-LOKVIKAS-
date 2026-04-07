from django.contrib import admin
from django.utils.html import format_html
from .models import (
    SiteSettings, Stat, Service, Scheme, Branch,
    Announcement, TeamMember, ContactMessage
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('📢 Notice Bar', {'fields': ('notice_text',)}),
        ('📞 Contact Info', {'fields': ('email', 'phone1', 'phone2', 'phone3', 'phone4', 'phone5')}),
        ('🏠 Hero Section', {'fields': ('hero_title', 'hero_subtitle')}),
        ('ℹ️ About Text', {'fields': ('about_text',)}),
        ('🦶 Footer', {'fields': ('footer_text',)}),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Stat)
class StatAdmin(admin.ModelAdmin):
    list_display = ('icon', 'number', 'label', 'order')
    list_editable = ('order',)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('icon', 'title', 'category', 'is_active', 'order')
    list_editable = ('is_active', 'order')
    list_filter = ('category', 'is_active')
    search_fields = ('title',)


@admin.register(Scheme)
class SchemeAdmin(admin.ModelAdmin):
    list_display = ('icon', 'title', 'interest_rate', 'duration', 'highlight', 'is_active', 'order')
    list_editable = ('highlight', 'is_active', 'order')
    search_fields = ('title',)


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('icon', 'name', 'label', 'phone', 'is_active', 'order')
    list_editable = ('is_active', 'order')


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'created_at')
    list_editable = ('is_active',)
    search_fields = ('title', 'content')
    readonly_fields = ('created_at',)


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'phone', 'is_active', 'order')
    list_editable = ('is_active', 'order')
    list_filter = ('role',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'subject', 'is_read', 'created_at')
    list_editable = ('is_read',)
    list_filter = ('is_read',)
    search_fields = ('name', 'phone', 'message')
    readonly_fields = ('name', 'phone', 'email', 'subject', 'message', 'created_at')

    def has_add_permission(self, request):
        return False

    def colored_read(self, obj):
        color = 'green' if obj.is_read else 'red'
        text = 'वाचले' if obj.is_read else 'नवीन'
        return format_html('<span style="color:{}">{}</span>', color, text)
    colored_read.short_description = 'स्थिती'
