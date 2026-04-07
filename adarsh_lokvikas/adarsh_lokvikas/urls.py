from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "श्री आदर्श लोकविकास - Admin"
admin.site.site_title = "Adarsh Lokvikas"
admin.site.index_title = "संस्था व्यवस्थापन पॅनेल"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('bank.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
