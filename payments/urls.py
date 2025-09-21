from django.contrib import admin
from django.urls import path
from payments.views import initiate_stk_push, pay_form, home
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("payments/pay/",views.pay_form, name="pay_form"),
    path("payments/stk/",views.initiate_stk_push, name="stk_push"),
    path('', views.home, name='home'),
]
