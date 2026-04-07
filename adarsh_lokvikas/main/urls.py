from django.urls import path
from . import views

urlpatterns = [
    # Public pages
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('schemes/', views.schemes, name='schemes'),
    path('branches/', views.branches, name='branches'),
    path('contact/', views.contact, name='contact'),

    # Admin panel
    path('admin-panel/login/', views.admin_login, name='admin_login'),
    path('admin-panel/logout/', views.admin_logout, name='admin_logout'),
    path('admin-panel/', views.admin_dashboard, name='admin_dashboard'),

    # Schemes CRUD
    path('admin-panel/schemes/', views.admin_schemes, name='admin_schemes'),
    path('admin-panel/schemes/add/', views.admin_scheme_add, name='admin_scheme_add'),
    path('admin-panel/schemes/<int:pk>/edit/', views.admin_scheme_edit, name='admin_scheme_edit'),
    path('admin-panel/schemes/<int:pk>/delete/', views.admin_scheme_delete, name='admin_scheme_delete'),

    # Branches CRUD
    path('admin-panel/branches/', views.admin_branches, name='admin_branches'),
    path('admin-panel/branches/add/', views.admin_branch_add, name='admin_branch_add'),
    path('admin-panel/branches/<int:pk>/edit/', views.admin_branch_edit, name='admin_branch_edit'),
    path('admin-panel/branches/<int:pk>/delete/', views.admin_branch_delete, name='admin_branch_delete'),

    # Enquiries
    path('admin-panel/enquiries/', views.admin_enquiries, name='admin_enquiries'),
    path('admin-panel/enquiries/<int:pk>/update/', views.admin_enquiry_update, name='admin_enquiry_update'),

    # Notices
    path('admin-panel/notices/', views.admin_notices, name='admin_notices'),
    path('admin-panel/notices/add/', views.admin_notice_add, name='admin_notice_add'),
    path('admin-panel/notices/<int:pk>/delete/', views.admin_notice_delete, name='admin_notice_delete'),

    # Settings
    path('admin-panel/settings/', views.admin_settings, name='admin_settings'),
]
