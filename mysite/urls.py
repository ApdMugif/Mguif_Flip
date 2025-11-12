"""mysite URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path,include,re_path
from django import views
from mguifapp import views
from django.conf import settings
from django.views.static import serve 


urlpatterns = [

# ==============================INVALID URLS==================================================
  re_path(r'^media/(?P<path>.*)$', serve,{'document_root': settings.MEDIA_ROOT}),
  re_path(r'^static/(?P<path>.*)$', serve,{'document_root': settings.STATIC_ROOT}),
# ==============================INVALID URLS END==================================================


# ================================================================================
    path('admin_django/', admin.site.urls), #Django Admin
    
    # path('', views.home, name ="home"),
    path('', views.home, name ="home"),
    # path('mguifadminlogin', views.mguifadminlogin, name='mguifadminlogin'),
    # path('skilldevcrsreg/', views.skd_usr_course_register_pgload, name ="skilldevcrsreg"),
    path('mailidverification/', views.skd_usr_mail_verification, name ="mailidverification"),
    # =================================Pages Load END===================================================

    # =================================Functionality URLS===================================================
    path('acntcrte/', views.skd_usr_create_account, name ="acntcrte"),
    path('acntlgn/', views.skd_usr_login_account, name ="acntlgn"),
    path('forgotpswd/', views.skd_usr_forgot_password, name ="forgotpswd"),
    path('profreg/', views.skd_usr_course_registration, name ="profreg"),
    path('mailotp/', views.mail_otp_verification, name ="mailotp"),
    
    # =================================Functionality URLS END===================================================
    path('mguifadmin/',include('mguifadmin.urls')),
    path('site/',include('mguifapp.urls')),
    
    
]

# ==============================INVALID URLS Handler==================================================

handler404 = 'mguifapp.views.error_404'

# ==============================INVALID URLS HandlerENDS==================================================
