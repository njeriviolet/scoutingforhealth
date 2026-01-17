"""
URL configuration for django_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # GET pages
    path('donation/', views.donation_page, name='donation_page'),
    path('donor/', views.donor_page, name='donor_page'),
    path('recipient/', views.recipient_page, name='recipient_page'),

    # POST endpoints
    path('donation-form/', views.donation_form, name='donation_form'),
    path('donor-form/', views.donor_form, name='donor_form'),
    path('recipient-form/', views.recipient_form, name='recipient_form'),
]


