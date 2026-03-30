from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("", RedirectView.as_view(url="/anketler/", permanent=True)),
    path("anketler/", include("anketler.urls")),
    path("hesaplar/", include("django.contrib.auth.urls")),
    path("admin/", admin.site.urls),
]
admin.site.site_header = "PANEL İŞTE "   
admin.site.site_title = "AYBOOOOO"             
admin.site.index_title = "ANKET İŞTE DOLDUR KAPAT"
from django.conf import settings

if settings.DEBUG:
    urlpatterns += [
        path("__debug__/", include("debug_toolbar.urls")),
    ]