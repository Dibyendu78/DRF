from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('customer/',include("app_customer.urls")),
    path('cbv_customer/',include("app_cbv_customer.urls")),
    path('viewset_customer/',include("app_viewset_customer.urls")),
]
