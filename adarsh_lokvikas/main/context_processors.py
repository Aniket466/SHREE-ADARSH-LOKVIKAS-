from .models import SiteSettings, Branch


def site_context(request):
    """Inject site settings and branch phones into every template."""
    settings = SiteSettings.get()
    branch_phones = list(Branch.objects.filter(is_active=True).values_list('phone', flat=True))
    return {
        'settings': settings,
        'branches_phones': branch_phones,
    }
