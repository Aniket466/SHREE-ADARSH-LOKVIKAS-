from django.shortcuts import render, redirect
from django.contrib import messages
from .models import (
    SiteSettings, Stat, Service, Scheme,
    Branch, Announcement, TeamMember, ContactMessage
)
from .forms import ContactForm


def get_context():
    """Common context shared across all pages"""
    return {
        'settings': SiteSettings.get(),
    }


def index(request):
    ctx = get_context()
    ctx['stats'] = Stat.objects.all()
    ctx['services'] = Service.objects.filter(is_active=True)[:4]
    ctx['schemes'] = Scheme.objects.filter(is_active=True, highlight=True)[:3]
    ctx['announcements'] = Announcement.objects.filter(is_active=True)[:3]
    return render(request, 'bank/index.html', ctx)


def about(request):
    ctx = get_context()
    ctx['team'] = TeamMember.objects.filter(is_active=True)
    return render(request, 'bank/about.html', ctx)


def services(request):
    ctx = get_context()
    ctx['loans'] = Service.objects.filter(is_active=True, category='loan')
    ctx['deposits'] = Service.objects.filter(is_active=True, category='deposit')
    ctx['digital'] = Service.objects.filter(is_active=True, category='digital')
    return render(request, 'bank/services.html', ctx)


def schemes(request):
    ctx = get_context()
    ctx['schemes'] = Scheme.objects.filter(is_active=True)
    return render(request, 'bank/schemes.html', ctx)


def branches(request):
    ctx = get_context()
    ctx['branches'] = Branch.objects.filter(is_active=True)
    return render(request, 'bank/branches.html', ctx)


def contact(request):
    ctx = get_context()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ आपला संदेश यशस्वीरित्या पाठवला गेला! आम्ही लवकरच संपर्क करू.')
            return redirect('contact')
        else:
            ctx['form'] = form
    else:
        ctx['form'] = ContactForm()
    return render(request, 'bank/contact.html', ctx)
