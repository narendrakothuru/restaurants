"""
URL configuration for rob project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path 

# Importing all app views
from cashier_dashboard import views as v1
from kitchen_dashboard import views as v2
from login import views as v3
from manage_menu import views as v4
from manage_user import views as v5
from order_status import views as v6
from payment import views as v7
from qr_menu import views as v8
from signup import views as v9
from take_order import views as v10
from view_order import views as v11
from waiter_dashboard import views as v12
from admin_panel import views as v13
from view_report import views as v14

# Importing static settings for Media
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cashier_dashboard/', v1.cashier_dashboard, name="cashier_dashboard"),
    path('kitchen_dashboard/', v2.kitchen_dashboard, name="kitchen_dashboard"),
    path('login/', v3.login, name="login"),
    path('manage_menu/', v4.manage_menu, name="manage_menu"),
    path('manage_user/', v5.manage_user, name="manage_user"),
    path('order_status/', v6.order_status, name="order_status"),
    path('payment/', v7.payment, name="payment"),
    path('payment_success/', v7.payment_success, name="payment_success"),
    path('qr_menu/', v8.qr_menu, name="qr_menu"),
    path('place_order/', v8.place_order, name="place_order"),
    path('signup/', v9.signup, name="signup"),
    path('take_order/', v10.take_order, name="take_order"),
    path('view_order/', v11.view_order, name="view_order"),
    path('view_report/', v14.view_report, name="view_report"),
    path('waiter_dashboard/', v12.waiter_dashboard, name="waiter_dashboard"),
    
    # Root URL points to Admin Panel
    path('', v13.admin_panel, name="admin_panel")
]

# Adding static media URL configurations
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)