from django.contrib import admin
from django.urls import path
from mguifapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

path('about', views.about, name ="about"),
path('rusa', views.rusa, name ="rusa"),
path('team', views.team, name ="team"),
path('avs', views.avs, name ="avs"),
path('iot', views.iot, name ="iot"),
path('hpc', views.hpc, name ="hpc"),
# path('hpc_interest', views.hpc_interest_request, name ="hpc_interest"),
path('ic', views.ic, name ="ic"),
path('neutraceuticals', views.neutraceuticals, name ="neutraceuticals"),
path('mobweb/', views.mobweb, name ="mobweb"),
path('tenders_old', views.tenders_old, name ="tenders_old"),
path('tenders', views.tenders, name ="tenders"),
# ===================CAREERS=====================
path('careers/', views.careers, name ="careers"),
# path('apply_careers/', views.careers_apply, name ="apply_careers"),
# path('careers_apply_acnt_asst/', views.careers_apply_acnt_asst, name ="careers_apply_acnt_asst"),
# ===================CAREERS END=====================
# ===================NEWS&EVENTS=====================
path('news_events', views.news_events, name ="news_events"),
path('news_PanlysNanotech', views.news_PanlysNanotech, name ="news_PanlysNanotech"),
path('news_PanlysNanotechNidiPrayas', views.news_PanlysNanotechNidiPrayas, name ="news_PanlysNanotechNidiPrayas"),
path('news_AWS_Public_Sector', views.news_AWS_Public_Sector, name ="news_AWS_Public_Sector"),
path('news_VisitDrRajanVarghese', views.news_VisitDrRajanVarghese, name ="news_VisitDrRajanVarghese"),
path('news_HPC_Launching', views.news_HPC_Launching, name ="news_HPC_Launching"),
path('news_PanlysBigDemoDay', views.news_PanlysBigDemoDay, name ="news_PanlysBigDemoDay"),
path('news_mgu_naac', views.news_mgu_naac, name ="news_mgu_naac"),

# ===================NEWS&EVENTS END=====================
path('contact', views.contact, name ="contact"),
path('signup/', views.skd_usr_signup, name ="signup"),
path('login', views.skd_usr_login, name ="login"),
path('pswdreset/', views.skd_usr_forgot_password, name ="pswdreset"),
path('newpswd/<token>/', views.skd_usr_new_password, name ="newpswd"),
path('skilldevinner/', views.skd_usr_std_home1, name ="skilldevinner"),
path('stdhome/', views.skd_usr_std_home, name ="stdhome"),
path('stdcrsepayment/', views.skd_usr_std_crse_payment, name ="stdcrsepayment"),
path('skilldevcrsreg/', views.skd_usr_course_register_pgload, name ="skilldevcrsreg"),

# ========================OTHERS===================

path('rusa_workshop/', views.rusa_workshop, name ="rusa_workshop"),
path('workshops/', views.workshops, name ="workshops"),

# ========================OTHERS===================

path('formtest/', views.formtest, name ="formtest"),

]

