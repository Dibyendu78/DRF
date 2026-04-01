from django.urls import path
from .views import register_customer, display_customer, update_patch_api, update_put_api, delete_api

urlpatterns = [
    path('', register_customer, name="register_customer"),
    path('display/', display_customer, name='display_customer'),
    path('update_patch_api/<int:pk>/', update_patch_api, name='update_api'),
    path('update_put_api/', update_put_api, name='update_put_api'),
    path('delete_api/', delete_api, name='delete_api'),
]
