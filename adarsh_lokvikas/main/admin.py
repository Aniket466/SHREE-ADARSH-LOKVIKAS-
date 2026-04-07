from django.contrib import admin
from .models import Branch, LoanScheme, Notice, ContactEnquiry, SiteSettings, GalleryImage


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'is_main', 'is_active']
    list_filter = ['is_main', 'is_active']
    search_fields = ['name', 'phone']


@admin.register(LoanScheme)
class LoanSchemeAdmin(admin.ModelAdmin):
    list_display = ['name', 'scheme_type', 'interest_rate', 'is_featured', 'is_active', 'order']
    list_filter = ['scheme_type', 'is_featured', 'is_active']
    search_fields = ['name']
    list_editable = ['order', 'is_active', 'is_featured']


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'created_at']
    list_filter = ['is_active']


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'mobile', 'subject', 'status', 'created_at']
    list_filter = ['status', 'subject']
    search_fields = ['name', 'mobile']
    list_editable = ['status']
    readonly_fields = ['name', 'mobile', 'subject', 'message', 'created_at']


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'order']
    list_editable = ['order', 'is_active']
