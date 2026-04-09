from django.urls import path
from .views import create_bill, purchase_history

urlpatterns = [
    path('', create_bill),
    path('history/<str:email>/', purchase_history),
]