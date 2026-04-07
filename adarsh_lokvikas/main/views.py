from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import Branch, LoanScheme, Notice, ContactEnquiry, SiteSettings, GalleryImage


# ─────────────────────────── PUBLIC PAGES ───────────────────────────

def index(request):
    settings = SiteSettings.get()
    notices = Notice.objects.filter(is_active=True)[:3]
    featured_schemes = LoanScheme.objects.filter(is_active=True, is_featured=True)[:4]
    return render(request, 'main/index.html', {
        'settings': settings,
        'notices': notices,
        'featured_schemes': featured_schemes,
    })


def about(request):
    settings = SiteSettings.get()
    return render(request, 'main/about.html', {'settings': settings})


def services(request):
    settings = SiteSettings.get()
    loan_schemes = LoanScheme.objects.filter(is_active=True, scheme_type='loan').order_by('order')
    deposit_schemes = LoanScheme.objects.filter(is_active=True, scheme_type='deposit').order_by('order')
    return render(request, 'main/services.html', {
        'settings': settings,
        'loan_schemes': loan_schemes,
        'deposit_schemes': deposit_schemes,
    })


def schemes(request):
    settings = SiteSettings.get()
    all_schemes = LoanScheme.objects.filter(is_active=True).order_by('order')
    return render(request, 'main/schemes.html', {
        'settings': settings,
        'schemes': all_schemes,
    })


def branches(request):
    settings = SiteSettings.get()
    all_branches = Branch.objects.filter(is_active=True)
    return render(request, 'main/branches.html', {
        'settings': settings,
        'branches': all_branches,
    })


def contact(request):
    settings = SiteSettings.get()
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        mobile = request.POST.get('mobile', '').strip()
        subject = request.POST.get('subject', '')
        message = request.POST.get('message', '').strip()

        errors = []
        if len(name) < 2:
            errors.append('कृपया आपले नाव लिहा.')
        if not mobile or len(mobile) != 10 or not mobile.isdigit():
            errors.append('कृपया वैध १० अंकी मोबाईल नंबर लिहा.')
        if len(message) < 5:
            errors.append('कृपया आपला संदेश लिहा.')

        if errors:
            return JsonResponse({'success': False, 'errors': errors})

        ContactEnquiry.objects.create(
            name=name, mobile=mobile,
            subject=subject, message=message
        )
        return JsonResponse({'success': True, 'message': '✅ धन्यवाद! आपला संदेश मिळाला. आम्ही लवकरच संपर्क करू.'})

    return render(request, 'main/contact.html', {'settings': settings})


# ─────────────────────────── ADMIN PANEL ───────────────────────────

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        messages.error(request, '❌ चुकीचे नाव किंवा पासवर्ड')
    return render(request, 'main/admin_login.html')


def admin_logout(request):
    logout(request)
    return redirect('admin_login')


@login_required(login_url='/admin-panel/login/')
def admin_dashboard(request):
    context = {
        'total_enquiries': ContactEnquiry.objects.count(),
        'new_enquiries': ContactEnquiry.objects.filter(status='new').count(),
        'total_schemes': LoanScheme.objects.filter(is_active=True).count(),
        'total_branches': Branch.objects.filter(is_active=True).count(),
        'recent_enquiries': ContactEnquiry.objects.all()[:5],
        'notices': Notice.objects.filter(is_active=True),
    }
    return render(request, 'main/admin_dashboard.html', context)


# ─── SCHEMES CRUD ───

@login_required(login_url='/admin-panel/login/')
def admin_schemes(request):
    schemes = LoanScheme.objects.all().order_by('order')
    return render(request, 'main/admin_schemes.html', {'schemes': schemes})


@login_required(login_url='/admin-panel/login/')
def admin_scheme_add(request):
    if request.method == 'POST':
        LoanScheme.objects.create(
            name=request.POST['name'],
            scheme_type=request.POST['scheme_type'],
            icon=request.POST.get('icon', '🏦'),
            description=request.POST['description'],
            interest_rate=request.POST.get('interest_rate', ''),
            duration=request.POST.get('duration', ''),
            min_amount=request.POST.get('min_amount') or None,
            max_amount=request.POST.get('max_amount') or None,
            is_featured='is_featured' in request.POST,
            order=request.POST.get('order', 0),
        )
        messages.success(request, '✅ योजना यशस्वीरित्या जोडली!')
        return redirect('admin_schemes')
    return render(request, 'main/admin_scheme_form.html', {'action': 'add'})


@login_required(login_url='/admin-panel/login/')
def admin_scheme_edit(request, pk):
    scheme = get_object_or_404(LoanScheme, pk=pk)
    if request.method == 'POST':
        scheme.name = request.POST['name']
        scheme.scheme_type = request.POST['scheme_type']
        scheme.icon = request.POST.get('icon', '🏦')
        scheme.description = request.POST['description']
        scheme.interest_rate = request.POST.get('interest_rate', '')
        scheme.duration = request.POST.get('duration', '')
        scheme.min_amount = request.POST.get('min_amount') or None
        scheme.max_amount = request.POST.get('max_amount') or None
        scheme.is_featured = 'is_featured' in request.POST
        scheme.is_active = 'is_active' in request.POST
        scheme.order = request.POST.get('order', 0)
        scheme.save()
        messages.success(request, '✅ योजना अद्यतनित केली!')
        return redirect('admin_schemes')
    return render(request, 'main/admin_scheme_form.html', {'action': 'edit', 'scheme': scheme})


@login_required(login_url='/admin-panel/login/')
def admin_scheme_delete(request, pk):
    scheme = get_object_or_404(LoanScheme, pk=pk)
    scheme.delete()
    messages.success(request, '🗑️ योजना हटवली.')
    return redirect('admin_schemes')


# ─── BRANCHES CRUD ───

@login_required(login_url='/admin-panel/login/')
def admin_branches(request):
    branches = Branch.objects.all()
    return render(request, 'main/admin_branches.html', {'branches': branches})


@login_required(login_url='/admin-panel/login/')
def admin_branch_add(request):
    if request.method == 'POST':
        Branch.objects.create(
            name=request.POST['name'],
            name_en=request.POST.get('name_en', ''),
            address=request.POST['address'],
            phone=request.POST['phone'],
            is_main='is_main' in request.POST,
        )
        messages.success(request, '✅ शाखा यशस्वीरित्या जोडली!')
        return redirect('admin_branches')
    return render(request, 'main/admin_branch_form.html', {'action': 'add'})


@login_required(login_url='/admin-panel/login/')
def admin_branch_edit(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    if request.method == 'POST':
        branch.name = request.POST['name']
        branch.name_en = request.POST.get('name_en', '')
        branch.address = request.POST['address']
        branch.phone = request.POST['phone']
        branch.is_main = 'is_main' in request.POST
        branch.is_active = 'is_active' in request.POST
        branch.save()
        messages.success(request, '✅ शाखा अद्यतनित केली!')
        return redirect('admin_branches')
    return render(request, 'main/admin_branch_form.html', {'action': 'edit', 'branch': branch})


@login_required(login_url='/admin-panel/login/')
def admin_branch_delete(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    branch.delete()
    messages.success(request, '🗑️ शाखा हटवली.')
    return redirect('admin_branches')


# ─── ENQUIRIES ───

@login_required(login_url='/admin-panel/login/')
def admin_enquiries(request):
    status_filter = request.GET.get('status', '')
    enquiries = ContactEnquiry.objects.all()
    if status_filter:
        enquiries = enquiries.filter(status=status_filter)
    return render(request, 'main/admin_enquiries.html', {
        'enquiries': enquiries,
        'status_filter': status_filter,
    })


@login_required(login_url='/admin-panel/login/')
def admin_enquiry_update(request, pk):
    enq = get_object_or_404(ContactEnquiry, pk=pk)
    if request.method == 'POST':
        enq.status = request.POST.get('status', enq.status)
        enq.admin_note = request.POST.get('admin_note', '')
        enq.save()
        messages.success(request, '✅ चौकशी अद्यतनित केली!')
    return redirect('admin_enquiries')


# ─── NOTICES ───

@login_required(login_url='/admin-panel/login/')
def admin_notices(request):
    notices = Notice.objects.all()
    return render(request, 'main/admin_notices.html', {'notices': notices})


@login_required(login_url='/admin-panel/login/')
def admin_notice_add(request):
    if request.method == 'POST':
        Notice.objects.create(
            title=request.POST['title'],
            content=request.POST.get('content', ''),
        )
        messages.success(request, '✅ सूचना जोडली!')
        return redirect('admin_notices')
    return render(request, 'main/admin_notice_form.html', {'action': 'add'})


@login_required(login_url='/admin-panel/login/')
def admin_notice_delete(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    notice.delete()
    messages.success(request, '🗑️ सूचना हटवली.')
    return redirect('admin_notices')


# ─── SITE SETTINGS ───

@login_required(login_url='/admin-panel/login/')
def admin_settings(request):
    site_settings = SiteSettings.get()
    if request.method == 'POST':
        site_settings.notice_text = request.POST.get('notice_text', site_settings.notice_text)
        site_settings.customer_service_phone = request.POST.get('customer_service_phone', site_settings.customer_service_phone)
        site_settings.email = request.POST.get('email', site_settings.email)
        site_settings.address = request.POST.get('address', site_settings.address)
        site_settings.office_hours = request.POST.get('office_hours', site_settings.office_hours)
        site_settings.tagline = request.POST.get('tagline', site_settings.tagline)
        site_settings.save()
        messages.success(request, '✅ सेटिंग्स जतन केल्या!')
        return redirect('admin_settings')
    return render(request, 'main/admin_settings.html', {'site_settings': site_settings})
