from django.urls import path
from .views import RegisterCustomerView, DisplayCustomerView, UpdateCustomerPatchView, UpdateCustomerPutView, DeleteCustomerView

urlpatterns = [
    path('register/', RegisterCustomerView.as_view(), name='register-customer'),
    path('display/', DisplayCustomerView.as_view(), name='display-customer'),
    path('update_patch/<int:pk>/', UpdateCustomerPatchView.as_view(), name='update-customer-patch'),
    path('update_put/', UpdateCustomerPutView.as_view(), name='update-customer-put'),
    path('delete/', DeleteCustomerView.as_view(), name='delete-customer'),
]
