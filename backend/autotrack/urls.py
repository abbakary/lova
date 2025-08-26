"""
AutoTrack Pro URL Configuration
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.users.urls')),
    path('api/customers/', include('apps.customers.urls')),
    path('api/inventory/', include('apps.inventory.urls')),
    path('api/orders/', include('apps.orders.urls')),
    path('api/jobcards/', include('apps.jobcards.urls')),
    path('api/invoices/', include('apps.invoices.urls')),
    path('api/visits/', include('apps.visits.urls')),
    path('api/dashboard/', include('apps.dashboard.urls')),
    path('api/workflow/', include('apps.workflow.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Admin site customization
admin.site.site_header = 'AutoTrack Pro Administration'
admin.site.site_title = 'AutoTrack Pro Admin'
admin.site.index_title = 'Welcome to AutoTrack Pro Administration'
