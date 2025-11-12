from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseServerError
from django.contrib.auth.models import User,auth
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from mguifapp.models import mguif_users,skd_user_profile,skd_programmes,mguif_career_applicants,hpc_interest
from mguifadmin.models import mguif_career_positions,mguif_career_position_skillset,mguif_tenders

from django.core.files.storage import FileSystemStorage  #File Storage to media folder
from .helpers import send_forget_password_mail,send_otp_mail_verification,send_success_apply_career
import uuid,random,re #re for mail regid validation, random for random number genaration

import traceback


import re

#PG Headers=====================
import jwt
import json
import requests
from pytz import timezone
from datetime import datetime
from django.utils import timezone
#PG Headers=====================

# Create your views here.
# ======================Page Loads========================
# def mguifadmin(request):
#     return render (request,'admin/mguif_admin.html')

def error_404(request,exception):
    print('Error 404')
    return render (request,'site/error.html',status=404)



def home(request):
    # return render (request,'home.html')
    return render(request,'admin/mguif_admin_login.html')

def skd_usr_signup(request):
    return render (request,'skd/skd_usr_signup.html')  

def skd_usr_login(request):
    return render (request,'skd/skd_usr_login.html') 


def skd_usr_forgot_password(request):
    return render (request,'skd/skd_usr_forgotpswd.html') 

def skd_usr_new_password(request,token ):
    context = {} 
    try:
        return render (request,'skd/skd_usr_changepswd.html')  
    except Exception as e:
        print(e)  

def skd_usr_course_register_pgload(request):
    courses = skd_programmes.objects.all()
    return render (request,'skd/skd_usr_course_register.html',{'courses':courses})

def loading(request):
    return render (request,'site/loadingAnimation.html')

def skd_usr_std_home1(request):
    return render (request,'skd/skd_usr_std_home.html')

def skd_usr_std_home(request):
    return render (request,'skd/skd_user_admin_home.html')

def about(request):
    return render (request,'site/about.html')

def rusa(request):
    return render (request,'site/rusa.html')

def iot(request):
    return render (request,'site/iot.html')

def avs(request):
    return render (request,'site/avs.html')

def hpc(request):
    return render (request,'site/hpc.html')

def ic(request):
    return render (request,'site/ic.html')

def team(request):
    return render (request,'site/team.html')


def neutraceuticals(request):
    return render (request,'site/neutraceuticals.html')

def mobweb(request):
    return render (request,'site/mobweb.html')

def careers(request):
    return render (request,'site/careers.html')

def rusa_workshop(request):
    return render (request,'site/rusa_workshop.html')

def workshops(request):
    return render (request,'site/seminar_workshop_conference.html')




# def hpc_interest_request(request):
#     try:
#         if request.method == 'POST':
#             firstname = request.POST['firstname']
#             lastname = request.POST['lastname']
#             form_course = request.POST['course']
#             form_department = request.POST['department']
#             areaofresearch = request.POST['areaofresearch']
#             yearofadmission = request.POST['yearofadmission']
#             yearofcompletion = request.POST['yearofcompletion']
#             form_semester = request.POST['semester']
#             nameofmentor = request.POST['nameofmentor']
#             dateofbirth = request.POST['dateofbirth']
#             form_email = request.POST['email']
#             form_mobile = request.POST['mobile']
#             form_address = request.POST['address']
#             form_address = form_address.replace('\n', ' ').replace('\r', '') #Removing the new line for CSV writing
#             new_interest = hpc_interest.objects.create(first_name=firstname,last_name=lastname,course=form_course,department=form_department,
#                                                        area_of_research=areaofresearch,year_of_admission=yearofadmission,year_of_completion=yearofcompletion,
#                                                        semester=form_semester,name_of_menter=nameofmentor,date_of_birth=dateofbirth,email=form_email,mobile=form_mobile,
#                                                        address=form_address)
#             new_interest.save()
#             messages.success(request,'Successfully Submit your interest, MGUIF team will reach you')
#             return render (request,'site/hpc_interest_form.html')
#         else:
#             print('ELSE POST')
#             return render (request,'site/hpc_interest_form.html')
#     except Exception as e:
#         print('Exception as hpc_interest',e)
#         return render (request,'site/hpc_interest_form.html')

def careers_apply(request):
    try:
        if request.method == "POST":
            career_applicant_f_Name = request.POST['career_applicant_f_Name']
            career_applicant_m_Name = request.POST['career_applicant_m_Name']
            career_applicant_l_Name = request.POST['career_applicant_l_Name']
            career_applicant_email = request.POST['career_applicant_email']
            career_applicant_mobile = request.POST['career_applicant_mobile']
            career_applicant_dob = request.POST['career_applicant_dob']
            career_applicant_gender = request.POST['career_applicant_gender']
            career_applicant_experience = request.POST['career_applicant_experience']
            career_applicant_applied_position = request.POST['career_applicant_applied_position']
            career_applicant_skill_1 = request.POST.get('career_applicant_skill_1', None)
            career_applicant_skill_2 = request.POST.get('career_applicant_skill_2', None)
            career_applicant_skill_3 = request.POST.get('career_applicant_skill_3', None)
            career_applicant_skill_4 = request.POST.get('career_applicant_skill_4', None)
            career_applicant_skill_5 = request.POST.get('career_applicant_skill_5', None)
            career_applicant_skill_6 = request.POST.get('career_applicant_skill_6', None)
            career_applicant_skill_7 = request.POST.get('career_applicant_skill_7', None)
            career_applicant_skill_8 = request.POST.get('career_applicant_skill_8', None)
            career_applicant_skill_9 = request.POST.get('career_applicant_skill_9', None)
            career_applicant_skill_10 = request.POST.get('career_applicant_skill_10', None)
            if 'cv_file' in request.FILES:
                cv_file = request.FILES['cv_file']
                career_applicant_cv_file_name = request.FILES['cv_file'].name
                career_applicant_cv_file_extention = career_applicant_cv_file_name.split('.')
                career_applicant_cv_file_new_name = 'cv_'+career_applicant_f_Name+'_'+career_applicant_mobile+'_'+career_applicant_email+'.'+career_applicant_cv_file_extention[-1]
                fs = FileSystemStorage(location='media/career_cv') #Location is useed to define a folder to save file inside the media folder
                cv_file_url = fs.save(career_applicant_cv_file_new_name, cv_file)
                cv_file_url = fs.base_location+'/'+cv_file_url #URl Retriving for DB Storing .baseurl is an inbuilt function
                print('CV_File URL :',cv_file_url,'\n')
            else:
                cv_file = 'cv_file is not uploaded'
                cv_file_url = 'cv_file is not uploaded' #In Exceptional case of file e Copy file URL not Found, It is not uploaded by user so we pass the string 'File is not upload by user'
                print('Else cv_file not uploaded')

            if 'cvr_ltr_file' in request.FILES:
                cvr_ltr_file = request.FILES['cvr_ltr_file']
                career_applicant_cvr_ltr_file_name = request.FILES['cvr_ltr_file'].name
                career_applicant_cvr_ltr_file_extention = career_applicant_cvr_ltr_file_name.split('.')
                career_applicant_cvr_ltr_file_new_name = 'cvr_ltr_'+career_applicant_f_Name+'_'+career_applicant_mobile+'_'+career_applicant_email+'.'+career_applicant_cvr_ltr_file_extention[-1]
                fs = FileSystemStorage(location='media/covering_letter') #Location is useed to define a folder to save file inside the media folder
                cvr_ltr_file_url = fs.save(career_applicant_cvr_ltr_file_new_name, cvr_ltr_file)
                cvr_ltr_file_url = fs.base_location+'/'+cvr_ltr_file_url #URl Retriving for DB Storing .baseurl is an inbuilt function
                print('Covering Letter File URL :',cvr_ltr_file_url,'\n')
            else:
                cvr_ltr_file = 'Covering letter is not uploaded by applicant'
                cvr_ltr_file_url = 'Covering letter is not uploaded by applicant' #In Exceptional case of file e Copy file URL not Found, It is not uploaded by user so we pass the string 'File is not upload by user'
                print('Else Covering Letter not uploaded')
            # ===================APPLICATION ID CREATION======================== 
            str_trimmed_position = career_applicant_applied_position[:2]
            cr_aaplicant_count =  mguif_career_applicants.objects.all().count()
            cr_aaplicant_count = cr_aaplicant_count+1
            career_applicant_id = '24MGUIFIN'+str_trimmed_position+str(cr_aaplicant_count)
            print('\ncareer_applicant_id',career_applicant_id,'cr_aaplicant_count',cr_aaplicant_count)
            # ===================APPLICATION ID CREATION======================== 
            # ===================APPLICATION SUBMITTED TIME========================
            current_datetime = timezone.datetime.now()
            # ===================APPLICATION SUBMITTED TIME========================

            # =====================SAVING DATA TO DB========================
            new_career_applicant = mguif_career_applicants.objects.create(cr_aplnt_application_id=career_applicant_id,cr_aplnt_first_name=career_applicant_f_Name,
                                                                          cr_aplnt_middle_name=career_applicant_m_Name,cr_aplnt_last_name=career_applicant_l_Name,
                                                                          cr_aplnt_email=career_applicant_email,cr_aplnt_mobile=career_applicant_mobile,cr_aplnt_dob=career_applicant_dob,
                                                                          cr_aplnt_gender=career_applicant_gender,cr_aplnt_experience=career_applicant_experience, cr_aplnt_applied_position=career_applicant_applied_position,
                                                                          cr_aplnt_cv_url=cv_file_url,cr_aplnt_cover_letter_url=cvr_ltr_file_url,cr_applicant_skill_1=career_applicant_skill_1,
                                                                          cr_applicant_skill_2=career_applicant_skill_2,cr_applicant_skill_3=career_applicant_skill_3,
                                                                          cr_applicant_skill_4=career_applicant_skill_4,cr_applicant_skill_5=career_applicant_skill_5,
                                                                          cr_applicant_skill_6=career_applicant_skill_6,cr_applicant_skill_7=career_applicant_skill_7,
                                                                          cr_applicant_skill_8=career_applicant_skill_8,cr_applicant_skill_9=career_applicant_skill_9,
                                                                          cr_applicant_skill_10=career_applicant_skill_10,cr_applicant_applied_date_time=current_datetime
                                                                          )
            # =====================SAVING DATA TO DB========================
            # =====================SENDING CONFIRM EMAIL TO APPLICANT========================
            user_email = career_applicant_email
            user_name = career_applicant_f_Name
            user_application_number = career_applicant_id
            send_success_apply_career(user_email,user_name,user_application_number)

            # =====================SENDING CONFIRM EMAIL TO APPLICANT========================
            contexts = {} # Dictonary of all values
            messages.success(request,f'Successfully submitted your application your Application number : {user_application_number}')
            # return render (request,'site/careers_apply.html',contexts)
            return redirect ('apply_careers')
        else:
            print('careers_apply function : POST Method Else ')
            return render (request,'site/careers_apply.html')

    except Exception as e:
        print('Exception careers_apply',e)
        messages.error(request,'Application is not submit properly please try later : {user_application_number}')
        return render (request,'site/careers_apply.html')
        
    


def careers_apply_acnt_asst(request):
    try:
        if request.method == "POST":
            career_applicant_f_Name = request.POST['career_applicant_f_Name']
            career_applicant_m_Name = request.POST['career_applicant_m_Name']
            career_applicant_l_Name = request.POST['career_applicant_l_Name']
            career_applicant_email = request.POST['career_applicant_email']
            career_applicant_mobile = request.POST['career_applicant_mobile']
            career_applicant_dob = request.POST['career_applicant_dob']
            career_applicant_gender = request.POST['career_applicant_gender']
            career_applicant_experience = request.POST['career_applicant_experience']
            career_applicant_applied_position = request.POST['career_applicant_applied_position']
            career_applicant_skill_1 = request.POST.get('career_applicant_skill_1', None)
            career_applicant_skill_2 = request.POST.get('career_applicant_skill_2', None)
            career_applicant_skill_3 = request.POST.get('career_applicant_skill_3', None)
            career_applicant_skill_4 = request.POST.get('career_applicant_skill_4', None)
            career_applicant_skill_5 = request.POST.get('career_applicant_skill_5', None)
            career_applicant_skill_6 = request.POST.get('career_applicant_skill_6', None)
            career_applicant_skill_7 = request.POST.get('career_applicant_skill_7', None)
            career_applicant_skill_8 = request.POST.get('career_applicant_skill_8', None)
            career_applicant_skill_9 = request.POST.get('career_applicant_skill_9', None)
            career_applicant_skill_10 = request.POST.get('career_applicant_skill_10', None)
            if 'cv_file' in request.FILES:
                cv_file = request.FILES['cv_file']
                career_applicant_cv_file_name = request.FILES['cv_file'].name
                career_applicant_cv_file_extention = career_applicant_cv_file_name.split('.')
                career_applicant_cv_file_new_name = 'cv_'+career_applicant_f_Name+'_'+career_applicant_mobile+'_'+career_applicant_email+'.'+career_applicant_cv_file_extention[-1]
                fs = FileSystemStorage(location='media/career_cv') #Location is useed to define a folder to save file inside the media folder
                cv_file_url = fs.save(career_applicant_cv_file_new_name, cv_file)
                cv_file_url = fs.base_location+'/'+cv_file_url #URl Retriving for DB Storing .baseurl is an inbuilt function
                print('CV_File URL :',cv_file_url,'\n')
            else:
                cv_file = 'cv_file is not uploaded'
                cv_file_url = 'cv_file is not uploaded' #In Exceptional case of file e Copy file URL not Found, It is not uploaded by user so we pass the string 'File is not upload by user'
                print('Else cv_file not uploaded')

            if 'cvr_ltr_file' in request.FILES:
                cvr_ltr_file = request.FILES['cvr_ltr_file']
                career_applicant_cvr_ltr_file_name = request.FILES['cvr_ltr_file'].name
                career_applicant_cvr_ltr_file_extention = career_applicant_cvr_ltr_file_name.split('.')
                career_applicant_cvr_ltr_file_new_name = 'cvr_ltr_'+career_applicant_f_Name+'_'+career_applicant_mobile+'_'+career_applicant_email+'.'+career_applicant_cvr_ltr_file_extention[-1]
                fs = FileSystemStorage(location='media/covering_letter') #Location is useed to define a folder to save file inside the media folder
                cvr_ltr_file_url = fs.save(career_applicant_cvr_ltr_file_new_name, cvr_ltr_file)
                cvr_ltr_file_url = fs.base_location+'/'+cvr_ltr_file_url #URl Retriving for DB Storing .baseurl is an inbuilt function
                print('Covering Letter File URL :',cvr_ltr_file_url,'\n')
            else:
                cvr_ltr_file = 'Covering letter is not uploaded by applicant'
                cvr_ltr_file_url = 'Covering letter is not uploaded by applicant' #In Exceptional case of file e Copy file URL not Found, It is not uploaded by user so we pass the string 'File is not upload by user'
                print('Else Covering Letter not uploaded')
            # ===================APPLICATION ID CREATION======================== 
            cr_aaplicant_count =  mguif_career_applicants.objects.all().count()
            cr_aaplicant_count = cr_aaplicant_count+1
            career_applicant_id = '24MGUIFTAE'+str(cr_aaplicant_count)
            print('career_applicant_id',career_applicant_id,'cr_aaplicant_count',cr_aaplicant_count)
            # ===================APPLICATION ID CREATION========================
            # ===================APPLICATION SUBMITTED TIME========================
            current_datetime = timezone.datetime.now()
            # ===================APPLICATION SUBMITTED TIME========================
            # =====================SAVING DATA TO DB========================
            new_career_applicant = mguif_career_applicants.objects.create(cr_aplnt_application_id=career_applicant_id,cr_aplnt_first_name=career_applicant_f_Name,
                                                                          cr_aplnt_middle_name=career_applicant_m_Name,cr_aplnt_last_name=career_applicant_l_Name,
                                                                          cr_aplnt_email=career_applicant_email,cr_aplnt_mobile=career_applicant_mobile,cr_aplnt_dob=career_applicant_dob,
                                                                          cr_aplnt_gender=career_applicant_gender,cr_aplnt_experience=career_applicant_experience, cr_aplnt_applied_position=career_applicant_applied_position,
                                                                          cr_aplnt_cv_url=cv_file_url,cr_aplnt_cover_letter_url=cvr_ltr_file_url,cr_applicant_skill_1=career_applicant_skill_1,
                                                                          cr_applicant_skill_2=career_applicant_skill_2,cr_applicant_skill_3=career_applicant_skill_3,
                                                                          cr_applicant_skill_4=career_applicant_skill_4,cr_applicant_skill_5=career_applicant_skill_5,
                                                                          cr_applicant_skill_6=career_applicant_skill_6,cr_applicant_skill_7=career_applicant_skill_7,
                                                                          cr_applicant_skill_8=career_applicant_skill_8,cr_applicant_skill_9=career_applicant_skill_9,
                                                                          cr_applicant_skill_10=career_applicant_skill_10,cr_applicant_applied_date_time=current_datetime
                                                                          )
            # =====================SAVING DATA TO DB========================
            # =====================SENDING CONFIRM EMAIL TO APPLICANT========================
            user_email = career_applicant_email
            user_name = career_applicant_f_Name
            user_application_number = career_applicant_id
            send_success_apply_career(user_email,user_name,user_application_number)

            # =====================SENDING CONFIRM EMAIL TO APPLICANT========================
            contexts = {} # Dictonary of all values
            messages.success(request,f'Successfully submitted your application your Application number : {user_application_number}')
            # return render (request,'site/careers_apply_acnt_asst.html',contexts)
            return redirect ('careers_apply_acnt_asst')
        else:
            print('careers_apply function : POST Method Else ')
            return render (request,'site/careers_apply_acnt_asst.html')

    except Exception as e:
        print('Exception careers_apply_acnt_asst',e)
        messages.error(request,'Application is not submit properly please try later : {user_application_number}')
        return render (request,'site/careers_apply_acnt_asst.html')
        


def tenders_old(request):
    return render (request,'site/tenders.html')

def tenders(request):
    try:
        all_tenders = mguif_tenders.objects.all().exclude(tender_delete_status=1). order_by('-tender_added_date_time')
        contexts = {'all_tenders':all_tenders}
        return render (request,'site/tenders_new.html',contexts)
    except Exception as e:
        traceback_str = traceback.format_exc()
        print('tenders_new traceback_str',traceback_str)
        return render (request,'site/tenders_new.html')

# ==================NEWS & EVENTS=========================================
def news_events(request):
    return render (request,'site/news_events.html')

def news_PanlysNanotech(request):
    return render (request,'site/news_events/news_PanlysNanotech.html')

def news_PanlysNanotechNidiPrayas(request):
    return render (request,'site/news_events/news_PanlysNidiPrayas.html')

def news_AWS_Public_Sector(request):
    return render (request,'site/news_events/news_AWS_Public_Sector.html')


def news_VisitDrRajanVarghese(request):
    return render (request,'site/news_events/news_VisitDrRajanVarghese.html')

def news_HPC_Launching(request):
    return render (request,'site/news_events/news_HPC_Launching.html')

def news_PanlysBigDemoDay(request):
    return render (request,'site/news_events/news_PanlysBigDemoDay.html')

def news_mgu_naac(request):
    return render (request,'site/news_events/news_MGU_Naac.html')

# ==================NEWS & EVENTS END=========================================

def contact(request):
    return render (request,'site/contact.html') 

     
def skd_usr_mail_verification(request):
    return render (request,'skd_usr_mail_otp_validation.html') 



def skd_usr_std_crse_payment(request):
    return render (request,'skd/skd_usr_course_payment.html') 


#=======================Global Variables============================

mailotp = 0
gl_username = ''

#=======================Global Variables END============================
# ======================Page Loads End========================

# =================================Functionality ===================================================

#1 ====== Skill Development Account Creation (SignUp)    =========================
def skd_usr_create_account(request):
    try:
        
        if request.method == 'POST':      
            usr_nme =  request.POST['email']
            usr_pswd = request.POST['password']
            usr_email = request.POST['email']
            usr_mobile = request.POST['mobile']
            usr_nme = usr_nme.replace(" ", "")
            usr_pswd = usr_pswd.replace(" ","")
            usr_mobile = usr_mobile.replace(" ","")

            pat = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
            if re.match(pat,usr_email):
                # x = User.objects.filter(username=usr_email).exists()
                # print('x', x,'username:',usr_email)
                if mguif_users.objects.filter(username=usr_email).exists():
                    # x = User.objects.get(username=usr_nme).pk
                    print('Mail ID already registered')
                    # messages.error(request,'email already registered !')   
                    messages.error(request,'Mail ID already registered')
                    return render (request,'skd/skd_usr_signup.html')
                else:
                    new_user = mguif_users.objects.create(username=usr_nme,password=usr_pswd,email=usr_email,is_active=0)
                    new_user.save()   
                    skd_new_user_id = mguif_users.objects.get(username=usr_nme).pk
                    new_user_prfl = skd_user_profile.objects.create(skd_usr_id=skd_new_user_id,skd_usr_mob=usr_mobile)
                    new_user_prfl.save()
                    print('User Created','==ID=',skd_new_user_id,usr_mobile)
                    messages.success(request,'Successfully created, please login')
                    return render (request,'skd/skd_usr_signup.html')
                # messages.success(request,'Successfully created, please login')
                # return render (request,'skd_usr_signup.html')
            else:
                print("Invalid Email Address")
                usrname_error = "Invalid Email ID"
                return render (request,'skd/skd_usr_signup.html',{'usrname_error':usrname_error})
        else:
            return render (request,'skd/skd_usr_signup.html')
    except Exception as e:
        print('Exception skd_usr_create_account',e)
        return render (request,'skd/skd_usr_signup.html')
#1 ====== Skill Development Account Creation (SignUp) END   =========================

#2 ====== Skill Development Account Login =========================
def skd_usr_login_account(request):
    try:
        if request.method == 'POST':  
            usr_nme = request.POST['email']
            usr_pswd = request.POST['password']
            # print('User Name :',usr_nme,'Passwd : ',usr_pswd)
            # user_name = mguif_users.objects.filter(username=usr_nme).exists()
            if mguif_users.objects.filter(username=usr_nme).exists():
                user_password = mguif_users.objects.get(username=usr_nme).password
                if user_password == usr_pswd:
                    user_status = mguif_users.objects.get(username=usr_nme).is_active
                    if user_status == 0:
                        print('Status 0 Please Activate ur Account')
                        rnd_number = random.randint(1000,9999)
                        print(rnd_number)
                        print('Sucess Ready To Send Mail')
                        usr_obj_email = usr_nme
                        otp = rnd_number
                        global mailotp
                        mailotp = otp
                        user_nme = mguif_users.objects.get(username=usr_nme).username
                        global gl_username
                        gl_username = user_nme
                        send_otp_mail_verification(usr_obj_email,otp)
                        messages.success(request,'Successfully send email! Please check your inbox') 
                        return render (request,'skd_usr_mail_otp_validation.html') 
                    else:
                        print('Acount is active')
                        user_nme = mguif_users.objects.get(username=usr_nme).username
                        return render (request,'skd/skd_user_admin_home.html',{'username':user_nme}) 
                else:
                    print('Password Error')
                    messages.error(request,'Password Error') 
                    return render (request,'skd/skd_usr_login.html')
            else:
                print('No User Exist')      
                messages.error(request,'No User Exist') 
                return render (request,'skd/skd_usr_login.html')
        else:
            return render (request,'skd/skd_usr_login.html')
    except Exception as e:
        print(e)
        return render (request,'skd/skd_usr_login.html')
#2 ====== Skill Development Account Login END =========================

#3 ====== Skill Development Forgot Password =========================
def skd_usr_forgot_password(request):
    try:
        if request.method == 'POST':  
            usr_nme = request.POST['email']
            if User.objects.filter(username = usr_nme).exists():
                user_obj = mguif_users.objects.get(username = usr_nme)
                print('x',user_obj)
                token = str(uuid.uuid4())
                send_forget_password_mail(user_obj,token)
                messages.success(request,'Successfully send email! Please check your inbox') 
                return render (request,'skd/skd_usr_forgotpswd.html') 
            else:
                messages.error(request,'Error!') 
                return render (request,'skd/skd_usr_forgotpswd.html')
        else:
            # messages.error(request,'Error') 
            return render (request,'skd/skd_usr_forgotpswd.html')
    except Exception as e:
        print(e)
        return render (request,'skd/skd_usr_forgotpswd.html')

#3 ====== Skill Development Forgot Password =========================

#4 ====== Skill Development User Profile Register =========================
def skd_usr_course_registration(request):

    try:
        if request.method == 'POST':  
            usr_salutation = request.POST['salutation']
            usr_firstname = request.POST['fname']
            usr_secondname = request.POST['sname']
            usr_thirdname = request.POST['lname']
            usr_gender = request.POST['gndr']
            usr_designation =  request.POST['desig']
            usr_firm =  request.POST['firm']
            usr_course = request.POST['corse']
            usr_course_fee = request.POST['fee']
            usr_address = request.POST['address']
            # new_profile_reg = skd_user_profile.objects.create(usr_salutation=usr_salutation,usr_firstname=usr_firstname,usr_secondname=usr_secondname,
            # usr_thirdname=usr_thirdname,usr_gender=usr_gender,usr_designation=usr_designation,usr_firm=usr_firm,usr_course=usr_course,
            # usr_course_fee=usr_course_fee,usr_address=usr_address)
            # new_profile_reg.save()   
            print('Sucess',usr_course_fee,usr_course)

# ======================================PG Integration Start======================================

            # with open("mguifapp/BillDeskHMACClient/config/config.json") as json_data_file:
            #     config = json.load(json_data_file)

            # url = "https://pguat.billdesk.io/payments/ve1_2/orders/create"

            # now = datetime.now(timezone('Asia/Kolkata'))

            # def createISO8601Timestamp(dateTimeZone):
            #     takeLastTwoDigit = dateTimeZone[-2:]
            #     removeLastTwoDigit = dateTimeZone[:-2]
            #     newDateTimeZone = removeLastTwoDigit + ":" + takeLastTwoDigit
            #     return newDateTimeZone

            # newDateTimeZone = createISO8601Timestamp(now.strftime('%Y-%m-%dT%H:%M:%S%z'))

            # headers = {
            #     "Content-Type": "application/jose",
            #     "Accept": "application/jose",
            #     "BD-Traceid": now.strftime("%Y%m%d%H%M%S%m"),
            #     "BD-Timestamp": now.strftime("%Y%m%d%H%M%S")
            # }

            # defaultHeaders = {
            #     "clientid": config['ClientID']
            # }

            # payload = {
            #     "mercid": config['MerchantID'],
            #     "orderid": "ORD"+now.strftime("%Y%m%d%H%M%S%m"),
            #     "amount": "300.00",
            #     "order_date": newDateTimeZone,
            #     "currency": "356",
            #     "ru": "https://services.billdesk.com/payment/process",
            #     "additional_info":
            #     {
            #         "additional_info1": "Details1",
            #         "additional_info2": "Details2"
            #     },
            #     "itemcode": "DIRECT",
            #     "device":
            #     {
            #         "init_channel": "internet",
            #         "ip": "61.2.213.98",
            #         "mac": "00-E0-4C-EE-A6-DF",
            #         "imei": "990000112233445",
            #         "user_agent": "Chrome/5.0",
            #         "accept_header": "text/html",
            #         "fingerprintid": "61b12c18b5d0cf901be34a23ca64bb19"
            #     }
            # }

            # secretKey = config['SecretKey']

            # token = jwt.encode(
            #     payload, secretKey, algorithm="HS256", headers=defaultHeaders)

            # print("JWT Request:", token)

            # response = requests.post(url, data=token, headers=headers)

            # print("Status Code", response.status_code)
            # print("PG Encrypted Response :", response.text)

            # responseJson = jwt.decode(
            #     response.text, secretKey, algorithms="HS256")
            # print("PG Decrypted Response:", responseJson)

# ======================================PG Integration ENDS======================================

           
            messages.success(request,'Successfully aaded the profile') 
            return render (request,'skd_usr_course_register.html') 
        else:
            courses = skd_programmes.objects.all()
            return render (request,'skd_usr_course_register.html',{'courses':courses})   
    except Exception as e:
        print(e)
        return render (request,'skd_usr_course_register.html') 

#4 ====== Skill Development User Profile Register inner END =========================

def mail_otp_verification(request):
    try:
        if request.method == 'POST': 
            txt_mailotp = int(request.POST['mailotp'])
            print('Mailotp',mailotp,'userotp',txt_mailotp)
            if txt_mailotp == mailotp:
                print('if OTP:',mailotp)
                user_status = mguif_users.objects.get(username=gl_username)
                # print('user_status :',user_status.is_active)
                user_status.is_active = 1
                user_status.save()   
                # print('Save Status',user_status.is_active)
                messages.success(request,'Successfully verified mail id') 
                return render (request,'skd/skd_user_admin_home.html',{'username':gl_username}) 
            else:
                messages.error(request,'Sorry your otp is invalid please try again') 
                return render (request,'skd/skd_usr_login.html') 
        else:
            print('Else OTP:',mailotp)
            return render (request,'skd/skd_usr_signup.html')
    except Exception as e:
        print('Exception mail_otp_verification',e)
        return render (request,'skd/skd_usr_signup.html')


def formtest(request):
    try:
        if request.method == 'POST': 
            
            my_array_json = request.POST.get('my_array')
            my_array = json.loads(my_array_json)
            
            print('my array',my_array)

            courses = mguif_career_positions.objects.all()
            print('formtest POST Method')
            return render (request,'site/formtest.html',{'courses':courses})



        else:
            print('Else Method')
            courses = mguif_career_positions.objects.all()
            # print('Try formtest',courses)
            return render (request,'site/formtest.html',{'courses':courses})

    except Exception as e:
        print('Exception formtest',e)
        return render (request,'site/formtest.html')

