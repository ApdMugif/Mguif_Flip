from django.contrib import admin
from django.urls import path
from mguifadmin import views

urlpatterns = [
path('mguifadmin', views.mguifadmin, name ="mguifadmin"),
path('adminhome', views.adminhome, name ="adminhome"),
path('mguifadminlogin', views.mguifadminlogin, name='mguifadminlogin'),
path('careerregistredapplicants', views.careerregistredapplicants, name='careerregistredapplicants'),
path('careerregistredapplicantssearch', views.career_registred_applicants_custom_search, name='careerregistredapplicantssearch'),
path('careerregistredapplicantsexportcsv', views.careerregistredapplicantsexportcsv, name='careerregistredapplicantsexportcsv'),
path('exportallshortlistedapplicants', views.export_csv_all_shortlisted_applicants, name='exportallshortlistedapplicants'),
path('careerregistredapplicantsexportpdf', views.careerregistredapplicantsexportpdf, name='careerregistredapplicantsexportpdf'),
path('careerapplicantstatus', views.careerapplicantstatus, name='careerapplicantstatus'),
path('shortlistedapplicants', views.shortlistedapplicants, name='shortlistedapplicants'),
path('shortlistmailsend', views.shortlistmailsend, name='shortlistmailsend'),
path('careerapplicantdelete', views.careerapplicantdelete, name='careerapplicantdelete'),
path('hpcinterestview', views.hpcinterestview, name='hpcinterestview'),
path('hpcinterestviewexportviewcsv', views.hpcinterestviewexportviewcsv, name='hpcinterestviewexportviewcsv'),
path('mguiftenders', views.mguiftenders, name='mguiftenders'),
path('mguifadmin3', views.mguifadmin3),
path('pptflip', views.pptflip, name='pptflip'),


path('404', views.page_not_found, name='404'),

]