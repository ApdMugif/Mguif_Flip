from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages
from mguifadmin.models import mguif_admin_users,mguif_career_positions,mguif_career_position_skillset,mguif_tenders
from mguifapp.models import mguif_career_applicants,hpc_interest
import csv #for CSV File Export
import os



from mguifapp.helpers import send_email_to_applicant

# ===============FOR PDF Genaration=================
from reportlab.lib.pagesizes import A4,letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
# ===============FOR PDF Genaration=================

# ===============FOR FILE Store and Delete==================
from django.core.files.storage import FileSystemStorage  #File Storage and Delete to media folder
# ===============FOR FILE Store and Delete==================

from django.core.paginator import Paginator #Pagenation

from datetime import datetime, time
import traceback
from io import BytesIO
from PIL import Image
import os 
from django.conf import settings






# Create your views here.

def mguifadmin(request):
    try:
        user_id = request.session.get('user_id')
        contexts = {'username':user_id}
        print('Function of mguifadmin')
        return render (request,'admin/mguif_admin_index.html',contexts)
    except Exception as e :
        user_id = request.session.get('user_id')
        contexts = {'username':user_id}
        print('Exception function of mguifadmin',e)
        return render (request,'admin/mguif_admin_index.html',contexts)


def adminhome(request):
    try:
        user_id = request.session.get('user_id')
        contexts = {'username':user_id}
        print('Function of adminhome')
        return render (request,'admin/mguif_admin_home.html',contexts)
    except Exception as e :
        user_id = request.session.get('user_id')
        contexts = {'username':user_id}
        print('Exception function of adminhome',e)
        return render (request,'admin/mguif_admin_home.html',contexts)
    
def careerregistredapplicants(request):
    try:
        user_id = request.session.get('user_id')
        print('Try careerregistredapplicants')
        all_applicants = mguif_career_applicants.objects.all().order_by('-id')
        paginator = Paginator(all_applicants, per_page=25)
        page_number = request.GET.get('page')
        all_applicants_page = paginator.get_page(page_number)
        contexts = {'all_applicants':all_applicants_page,'username':user_id} # Dictonary of all values
        return render(request,'admin/mguif_admin_registred_applicants.html',contexts)

    except Exception as e :
        print('Exception careerregistredapplicants', e) 
        # messages.error(request,'Exceptional Error Not Success Please Try Again:',e)
        traceback_str = traceback.format_exc()
        print('traceback_str',traceback_str) 
        all_applicants = mguif_career_applicants.objects.all().order_by('-id')
        paginator = Paginator(all_applicants, per_page=50)
        page_number = request.GET.get('page')
        all_applicants_page = paginator.get_page(page_number)
        contexts = {'all_applicants':all_applicants_page,'username':user_id} # Dictonary of all values
        return render(request,'admin/mguif_admin_registred_applicants.html',contexts)
         

def career_registred_applicants_custom_search(request):
    try:
        user_id = request.session.get('user_id')
        if 'btn_custom_search' in request.POST:
            search_position = request.POST['searchposition']
            print('Yes')
            all_applicants = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position).order_by('-id')
            # ===========PAGENATION=================
            paginator = Paginator(all_applicants, per_page=25)
            page_number = request.GET.get('page')
            all_applicants_page = paginator.get_page(page_number)
            # ===========PAGENATION=================
            contexts = {'all_applicants':all_applicants_page,'username':user_id,'search_position':search_position} # Dictonary of all values
            return render (request,'admin/mguif_admin_registred_applicants.html',contexts)
        else:
            search_position = request.GET.get('search_position')
            print('search_position:', search_position)
            all_applicants = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position).order_by('-id')
            # ===========PAGENATION=================
            paginator = Paginator(all_applicants, per_page=25)
            page_number = request.GET.get('page')

            all_applicants_page = paginator.get_page(page_number)
            # ===========PAGENATION=================
            contexts = {'all_applicants':all_applicants_page,'username':user_id,'search_position':search_position} # Dictonary of all values
            return render (request,'admin/mguif_admin_registred_applicants.html',contexts)

        


        # # ===================================================CUSTOM SEARCH===================================================================    
        # if 'btn_custom_search' in request.POST:
        #     print('Post Button Custom Search SINO')
        #     if search_start_date=='' or search_end_date=='':
        #         all_applicants = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position).order_by('-id')

        #         # ===========PAGENATION=================
        #         paginator = Paginator(all_applicants, per_page=25)
        #         page_number = request.GET.get('page')
        #         all_applicants_page = paginator.get_page(page_number)
        #         # ===========PAGENATION=================
        #         contexts = {'all_applicants':all_applicants_page,'username':user_id} # Dictonary of all values

        #         return render (request,'admin/mguif_admin_registred_applicants.html',contexts) 
        #     else:
        #         my_start_time = time(00,00,00)  # Replace with your desired time (hours, minutes,second)
        #         my_end_time = time(23,59,59)  # Replace with your desired time (hours, minutes,second)
        #         # Combine the date and time to create a new datetime
        #         search_start_date = datetime.strptime(search_start_date, '%Y-%m-%d') # the format of date is string and we need to convert it into datetime for data retriving
        #         search_end_date = datetime.strptime(search_end_date, '%Y-%m-%d') # the format of date is string and we need to convert it into datetime for data retriving
        #         search_start_date = datetime.combine(search_start_date,my_start_time) #need to add time for fetching data from db based on date so we combain combain time for this
        #         search_end_date = datetime.combine(search_end_date, my_end_time) #need to add time for fetching data from db based on date so we combain combain time for this

        #         all_applicants = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position,cr_applicant_applied_date_time__range=(search_start_date, search_end_date))
        #         print('POST if career_registred_applicants_search\n')
        #         print('search_start_date',search_start_date,'\n','search_end_date',search_end_date)
        #         contexts = {'all_applicants':all_applicants,'username':user_id}
        #         return render (request,'admin/mguif_admin_registred_applicants.html',contexts)
        # # ===================================================CUSTOM SEARCH END===================================================================    
        # # ===================================================CUSTOM SEARCH IN SHORTLISED APPLICANTS===================================================================    
        # elif 'btn_custom_search_shortlisted' in request.POST:
        #     print('\nPost Button Custom Search Shortlisted')
        #     if search_start_date=='' or search_end_date=='':
        #         all_shortlisted_applicants = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position,cr_applicant_selection_status='SELECTED').order_by('-id')
        #         contexts = {'all_applicants':all_shortlisted_applicants,'username':user_id}
        #         return render (request,'admin/mguif_admin_shortlisted_applicants.html',contexts)
        #     else:
        #         my_start_time = time(00,00,00)  # Replace with your desired time (hours, minutes,second)
        #         my_end_time = time(23,59,59)  # Replace with your desired time (hours, minutes,second)
        #         # Combine the date and time to create a new datetime
        #         search_start_date = datetime.strptime(search_start_date, '%Y-%m-%d') # the format of date is string and we need to convert it into datetime for data retriving
        #         search_end_date = datetime.strptime(search_end_date, '%Y-%m-%d') # the format of date is string and we need to convert it into datetime for data retriving
        #         search_start_date = datetime.combine(search_start_date,my_start_time) #need to add time for fetching data from db based on date so we combain combain time for this
        #         search_end_date = datetime.combine(search_end_date, my_end_time) #need to add time for fetching data from db based on date so we combain combain time for this
        #         all_applicants = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position,cr_applicant_applied_date_time__range=(search_start_date, search_end_date),cr_applicant_selection_status='SELECTED')
        #         print('POST if career_registred_applicants_search\n')
        #         print('search_start_date',search_start_date,'\n','search_end_date',search_end_date)
        #         contexts = {'all_applicants':all_applicants,'username':user_id}
        #         return render (request,'admin/mguif_admin_shortlisted_applicants.html',contexts)
        # # ===================================================CUSTOM SEARCH END===================================================================     btn_custom_csv_shortlisted
        # elif 'btn_custom_csv' in request.POST:
        #     print('POST Button Custon CSV career_registred_applicants_custom_search')
        #     if search_start_date=='' or search_end_date=='' and search_position != '':
        #         print('search_start_date and search_end_date is empty')
        #         # ==========================================METHOD 2======================================================
        #         response = HttpResponse(content_type='text/csv')
        #         response['Content-Disposition'] = 'attachment; filename="CareerApplicantsList.csv"'
        #         writer = csv.writer(response)
        #         writer.writerow(['Sl.No','First name','Middle name','Last name','Email ID','Mobile Number','Date of birth','Applied position','Year of experience','Skill 1','Skill 2','Skill 3','Skill 4','Skill 5'
        #                         'Skill 6','Skill 7','Skill 8','Skill 9','Skill 10'])
        #         # retrieve data from the database
        #         my_data = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position)
        #         # add serial numbers to each row
        #         for i, data in enumerate(my_data, start=1):
        #             writer.writerow([i, data.cr_aplnt_first_name, 
        #                                 data.cr_aplnt_middle_name,
        #                                 data.cr_aplnt_last_name,
        #                                 data.cr_aplnt_email,
        #                                 data.cr_aplnt_mobile,
        #                                 data.cr_aplnt_dob,
        #                                 data.cr_aplnt_applied_position,
        #                                 data.cr_aplnt_experience,
        #                                 data.cr_applicant_skill_1,
        #                                 data.cr_applicant_skill_2,
        #                                 data.cr_applicant_skill_3,
        #                                 data.cr_applicant_skill_4,
        #                                 data.cr_applicant_skill_5,
        #                                 data.cr_applicant_skill_6,
        #                                 data.cr_applicant_skill_7,
        #                                 data.cr_applicant_skill_8,
        #                                 data.cr_applicant_skill_9,
        #                                 data.cr_applicant_skill_10,
        #                                 ])
        #         return response
        #         # ================================================================================================
        # # ===================================================CUSTOM SEARCH END===================================================================     
        # # ===================================================CUSTOM SEARCH FOR SHORTLIST CANDIDATE===============================================  
        # elif 'btn_custom_csv_shortlisted' in request.POST:
        #     print('POST Button Custon CSV btn_custom_csv_shortlisted')
        #     if search_start_date=='' or search_end_date=='' and search_position != '':
        #         print('search_start_date and search_end_date is empty')
        #         # ==========================================METHOD 2======================================================
        #         response = HttpResponse(content_type='text/csv')
        #         response['Content-Disposition'] = 'attachment; filename="Shortlisted_CareerApplicantsList.csv"'
        #         writer = csv.writer(response)
        #         writer.writerow(['Sl.No','First name','Middle name','Last name','Email ID','Mobile Number','Date of birth','Applied position','Year of experience','Skill 1','Skill 2','Skill 3','Skill 4','Skill 5',
        #                         'Skill 6','Skill 7','Skill 8','Skill 9','Skill 10','Status'])
        #         # retrieve data from the database
        #         my_data = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position,cr_applicant_selection_status='SELECTED').order_by('id')
        #         # add serial numbers to each row
        #         for i, data in enumerate(my_data, start=1):
        #             writer.writerow([i, data.cr_aplnt_first_name, 
        #                                 data.cr_aplnt_middle_name,
        #                                 data.cr_aplnt_last_name,
        #                                 data.cr_aplnt_email,
        #                                 data.cr_aplnt_mobile,
        #                                 data.cr_aplnt_dob,
        #                                 data.cr_aplnt_applied_position,
        #                                 data.cr_aplnt_experience,
        #                                 data.cr_applicant_skill_1,
        #                                 data.cr_applicant_skill_2,
        #                                 data.cr_applicant_skill_3,
        #                                 data.cr_applicant_skill_4,
        #                                 data.cr_applicant_skill_5,
        #                                 data.cr_applicant_skill_6,
        #                                 data.cr_applicant_skill_7,
        #                                 data.cr_applicant_skill_8,
        #                                 data.cr_applicant_skill_9,
        #                                 data.cr_applicant_skill_10,
        #                                 data.cr_applicant_selection_status,
        #                                 ])
        #         return response
        #         # ================================================METHOD2 END================================================
        #     # ===================================================CUSTOM SEARCH FOR SHORTLIST CANDIDATE END===============================================
        #     else:
        #         print('search_start_date and search_end_date is empty')
        #         # ==========================================METHOD 2======================================================
        #         response = HttpResponse(content_type='text/csv')
        #         response['Content-Disposition'] = 'attachment; filename="Shortlisted_CareerApplicantsList.csv"'
        #         writer = csv.writer(response)
        #         writer.writerow(['Sl.No','First name','Middle name','Last name','Email ID','Mobile Number','Date of birth','Applied position','Year of experience','Skill 1','Skill 2','Skill 3','Skill 4','Skill 5',
        #                         'Skill 6','Skill 7','Skill 8','Skill 9','Skill 10','Status'])
        #         # retrieve data from the database
        #         my_data = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position,cr_applicant_applied_date_time__range=(search_start_date, search_end_date),cr_applicant_selection_status='SELECTED').order_by('id')
        #         # add serial numbers to each row
        #         for i, data in enumerate(my_data, start=1):
        #             writer.writerow([i, data.cr_aplnt_first_name, 
        #                                 data.cr_aplnt_middle_name,
        #                                 data.cr_aplnt_last_name,
        #                                 data.cr_aplnt_email,
        #                                 data.cr_aplnt_mobile,
        #                                 data.cr_aplnt_dob,
        #                                 data.cr_aplnt_applied_position,
        #                                 data.cr_aplnt_experience,
        #                                 data.cr_applicant_skill_1,
        #                                 data.cr_applicant_skill_2,
        #                                 data.cr_applicant_skill_3,
        #                                 data.cr_applicant_skill_4,
        #                                 data.cr_applicant_skill_5,
        #                                 data.cr_applicant_skill_6,
        #                                 data.cr_applicant_skill_7,
        #                                 data.cr_applicant_skill_8,
        #                                 data.cr_applicant_skill_9,
        #                                 data.cr_applicant_skill_10,
        #                                 data.cr_applicant_selection_status,
        #                                 ])
        #         return response
        # else:
        #     print('POST method else career_registred_applicants_custom_search')
        #     return redirect('shortlistedapplicants')

    except Exception as e:
        messages.error(request,'Exceptional Error career_registred_applicants_search.')
        print('Exceptional Error career_registred_applicants_search : ',e)
        traceback_str = traceback.format_exc()
        print('traceback_str',traceback_str)
        return redirect('careerregistredapplicants')
        # contexts = {'username':user_id}
        # return render (request,'admin/mguif_admin_registred_applicants.html',contexts)

def careerapplicantstatus(request):
    try:
        user_id = request.session.get('user_id')

        if request.method == 'POST':
            cadidate_status = request.POST['candidate_status']
            cadidate_pk = request.POST['candidate_status_change_id'] #cadidate_pk = primary key of application
            

            search_position = request.GET.get('search_position')
            print('search_position',search_position)

            print('TRY careerapplicantstatus',user_id,cadidate_status,cadidate_pk) 
            cadidate_info = mguif_career_applicants.objects.get(id=cadidate_pk)
            cadidate_info.cr_applicant_selection_status = cadidate_status
            cadidate_info.save()
            print('Successfully Change the status')
            messages.success(request,'Successfully update the shortlist')
            # return redirect('careerapplicantstatus')
            return redirect(request.POST.get('current_url'))
        else:
            all_applicants = mguif_career_applicants.objects.all().order_by('-id')
            # ===========PAGENATION=================
            paginator = Paginator(all_applicants, per_page=25)
            page_number = request.GET.get('page')
            all_applicants_page = paginator.get_page(page_number)
            # ===========PAGENATION=================
            contexts = {'all_applicants':all_applicants_page,'username':user_id} # Dictonary of all values
            return render (request,'admin/mguif_admin_registred_applicants.html',contexts)
        


            # search_position = request.GET.get('search_position')
            # print('search_position:', search_position)
            # all_applicants = mguif_career_applicants.objects.filter(cr_aplnt_applied_position=search_position).order_by('-id')
            # # ===========PAGENATION=================
            # paginator = Paginator(all_applicants, per_page=25)
            # page_number = request.GET.get('page')

            # all_applicants_page = paginator.get_page(page_number)
            # # ===========PAGENATION=================
            # contexts = {'all_applicants':all_applicants_page,'username':user_id,'search_position':search_position} # Dictonary of all values
            # return render (request,'admin/mguif_admin_registred_applicants.html',contexts)





        # ==========22April2024=================================================

        # if request.method == 'POST':
        #     cadidate_status = request.POST['candidate_status']
        #     cadidate_pk = request.POST['candidate_status_change_id'] #cadidate_pk = primary key of application
        #     print('TRY careerapplicantstatus',user_id,cadidate_status,cadidate_pk) 
        #     cadidate_info = mguif_career_applicants.objects.get(id=cadidate_pk)
        #     cadidate_info.cr_applicant_selection_status = cadidate_status
        #     cadidate_info.save()
        #     print('Successfully Change the status')
        #     messages.success(request,'Successfully update the shortlist')
        #     return redirect('careerapplicantstatus')
        # else:
        #     all_applicants = mguif_career_applicants.objects.all().order_by('-id')
        #     contexts = {'all_applicants':all_applicants,'username':user_id} # Dictonary of all values
        #     return render (request,'admin/mguif_admin_registred_applicants.html',contexts)
        # ==========22April2024=================================================

    except Exception as e:
        user_id = request.session.get('user_id')
        # Get the traceback as a string
        traceback_str = traceback.format_exc()
        print('traceback_str',traceback_str)
        # You can now log or use the traceback_str as needed
        print('Exceptional Error careerapplicantstatus : ',e)
        messages.warning(request,'Exceptional Error careerapplicantstatus contact Developer ')
        contexts = {'all_applicants':all_applicants,'username':user_id} # Dictonary of all values
        return render (request,'admin/mguif_admin_registred_applicants.html',contexts)
    


def careerapplicantdelete(request):
    try:
        user_id = request.session.get('user_id')
        if request.method == 'POST':
            delete_application_id = request.POST['deletepackageid']
            delete_application = mguif_career_applicants.objects.get(id=delete_application_id)
            cv_url = delete_application.cr_aplnt_cv_url
            cv_file_name = cv_url.split('/') #we need to split the url to get the name of the file
            cv_file_name = cv_file_name[-1] #last part after / it is name of the file -1 is using for getting the last part of the url
            print('cv_file_name',cv_file_name,'\n')
            fs = FileSystemStorage(location='media/career_cv') #Location is useed to define a folder to save file inside the media folder
            fs.delete(cv_file_name)
            delete_application.delete()
            print('Sucessfully Delete the file and Data from DB')
            all_applicants = mguif_career_applicants.objects.all()
            contexts = {'all_applicants':all_applicants} # Dictonary of all values
            messages.success(request,'Successfully delete the data.')
            return redirect('careerregistredapplicants')
            # return render (request,'admin/mguif_admin_add_position.html',contexts)
        else:
            messages.error(request,'Sorry data not deleted.')
            return redirect('careerregistredapplicants')
    except Exception as e :
        print('Exceptional Error',e)
        messages.error(request,'Exceptional Error Not Success Please Try Again:',e)
        all_applicants = mguif_career_applicants.objects.all()
        contexts = {'all_applicants':all_applicants} # Dictonary of all values
        return redirect('careerregistredapplicants')
        # return render (request,'admin/mguif_admin_add_position.html',contexts)

#=====================================================================================PDF EXPORT=================================================================================================
def careerregistredapplicantsexportpdf(request):
    try:
        # Get data to export as a list of lists
        data = [['Name', 'Age', 'City'],
                ['John', 25, 'New York'],
                ['Jane', 30, 'Chicago'],
                ['Bob', 40, 'Los Angeles']]
        
        details = mguif_career_applicants.objects.all().values_list('cr_aplnt_first_name','cr_aplnt_middle_name',
                                                                    'cr_aplnt_last_name','cr_aplnt_email','cr_aplnt_mobile',
                                                                    'cr_aplnt_apply_position_id__mguif_career_postion_name',
                                                                    'cr_applicant_skill_1','cr_applicant_skill_2','cr_applicant_skill_3',
                                                                    'cr_applicant_skill_4','cr_applicant_skill_5')

        print(details)

        # Create a new PDF document with the appropriate page size
        filename = "data.pdf"
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        doc = SimpleDocTemplate(response, pagesize=A4)

        # Create a table from the data and apply styles
        table_data = [['Field 1', 'Field 2', 'Field 3','Field 4', 'Field 5', 'Field 6','Field 7', 'Field 8', 'Field 9','Field 10', 'Field 11']] + list(details)
        table = Table(table_data)
        # style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        #                     ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        #                     ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        #                     ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        #                     ('FONTSIZE', (0, 0), (-1, 0), 10),
        #                     ('BOTTOMPADDING', (0, 0), (0, 0), 5),
        #                     ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        #                     ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        #                     ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        #                     ('FONTSIZE', (0, 1), (-1, -1), 10),
        #                     ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        #                     ('BOTTOMPADDING', (0, 1), (-1, -1), 8)])
        # table.setStyle(style)

        # Add the table to the document and build it
        elements = [table]
        doc.build(elements)

        return response
# ================================================================================================
    except Exception as e :
        print('Exception careerregistredapplicantsexportcsv', e)   
        messages.error(request,'Exceptional Error Not Success Please Try Again:',e)
        all_positions = mguif_career_positions.objects.all()
        all_skills = mguif_career_position_skillset.objects.all()
        all_applicants = mguif_career_applicants.objects.all()
        contexts = {'all_positions':all_positions,'all_skills':all_skills,
                    'all_applicants':all_applicants} # Dictonary of all values
        return render (request,'admin/mguif_admin_registred_applicants.html',contexts) 

#=====================================================================================PDF EXPORT=================================================================================================

def careerregistredapplicantsexportcsv(request):
    try:
# ==========================================METHOD 1======================================================
        # print('Hi')
        # response = HttpResponse(content_type = 'text/csv')
        # writer = csv.writer(response)
        # writer.writerow(['First Name','Middle Name','Last Name','Email ID','Mobile Number','Position Apply','Skill 1','Skill 2','Skill 3','Skill 4','Skill 5'])
        # details = mguif_career_applicants.objects.all().values_list('cr_aplnt_first_name','cr_aplnt_middle_name',
        #                                                             'cr_aplnt_last_name','cr_aplnt_email','cr_aplnt_mobile',
        #                                                             'cr_aplnt_apply_position_id__mguif_career_postion_name',
        #                                                             'cr_applicant_skill_1','cr_applicant_skill_2','cr_applicant_skill_3',
        #                                                             'cr_applicant_skill_4','cr_applicant_skill_5')
        # print('details', details)
        # for i in details:
        #     writer.writerow(i)
        # response['Content-Disposition'] = 'attachment; filename="CareerApplicantsList.csv"'
        # return(response)
# ================================================================================================

# ==========================================METHOD 2======================================================
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="CareerApplicantsList.csv"'
        writer = csv.writer(response)
        writer.writerow(['Sl.No','First name','Middle name','Last name','Email ID','Mobile Number','Date of birth','Applied position','Year of experience','Skill 1','Skill 2','Skill 3','Skill 4','Skill 5'
                         'Skill 6','Skill 7','Skill 8','Skill 9','Skill 10'])
        # retrieve data from the database
        my_data = mguif_career_applicants.objects.all()
        # add serial numbers to each row
        for i, data in enumerate(my_data, start=1):
            writer.writerow([i, data.cr_aplnt_first_name, 
                                data.cr_aplnt_middle_name,
                                data.cr_aplnt_last_name,
                                data.cr_aplnt_email,
                                data.cr_aplnt_mobile,
                                data.cr_aplnt_dob,
                                data.cr_aplnt_applied_position,
                                data.cr_aplnt_experience,
                                data.cr_applicant_skill_1,
                                data.cr_applicant_skill_2,
                                data.cr_applicant_skill_3,
                                data.cr_applicant_skill_4,
                                data.cr_applicant_skill_5,
                                data.cr_applicant_skill_6,
                                data.cr_applicant_skill_7,
                                data.cr_applicant_skill_8,
                                data.cr_applicant_skill_9,
                                data.cr_applicant_skill_10,
                                ])
        return response
# ================================================================================================
    except Exception as e :
        print('Exception careerregistredapplicantsexportcsv', e)  
        messages.error(request,'Exceptional Error Not Success Please Try Again',e) 
        all_positions = mguif_career_positions.objects.all()
        all_skills = mguif_career_position_skillset.objects.all()
        all_applicants = mguif_career_applicants.objects.all()
        contexts = {'all_positions':all_positions,'all_skills':all_skills,
                    'all_applicants':all_applicants} # Dictonary of all values
        return render (request,'admin/mguif_admin_registred_applicants.html',contexts)

def export_csv_all_shortlisted_applicants(request):
    try:
# ==========================================METHOD 1======================================================
        # print('Hi')
        # response = HttpResponse(content_type = 'text/csv')
        # writer = csv.writer(response)
        # writer.writerow(['First Name','Middle Name','Last Name','Email ID','Mobile Number','Position Apply','Skill 1','Skill 2','Skill 3','Skill 4','Skill 5'])
        # details = mguif_career_applicants.objects.all().values_list('cr_aplnt_first_name','cr_aplnt_middle_name',
        #                                                             'cr_aplnt_last_name','cr_aplnt_email','cr_aplnt_mobile',
        #                                                             'cr_aplnt_apply_position_id__mguif_career_postion_name',
        #                                                             'cr_applicant_skill_1','cr_applicant_skill_2','cr_applicant_skill_3',
        #                                                             'cr_applicant_skill_4','cr_applicant_skill_5')
        # print('details', details)
        # for i in details:
        #     writer.writerow(i)
        # response['Content-Disposition'] = 'attachment; filename="CareerApplicantsList.csv"'
        # return(response)
# ================================================================================================

# ==========================================METHOD 2======================================================
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="CareerApplicantsList.csv"'
        writer = csv.writer(response)
        writer.writerow(['Sl.No','First name','Middle name','Last name','Email ID','Mobile Number','Date of birth','Applied position','Year of experience','Skill 1','Skill 2','Skill 3','Skill 4','Skill 5',
                         'Skill 6','Skill 7','Skill 8','Skill 9','Skill 10','Status'])
        # retrieve data from the database
        # my_data = mguif_career_applicants.objects.all()
        my_data = mguif_career_applicants.objects.filter(cr_applicant_selection_status='SELECTED').order_by('id')
        # add serial numbers to each row
        for i, data in enumerate(my_data, start=1):
            writer.writerow([i, data.cr_aplnt_first_name, 
                                data.cr_aplnt_middle_name,
                                data.cr_aplnt_last_name,
                                data.cr_aplnt_email,
                                data.cr_aplnt_mobile,
                                data.cr_aplnt_dob,
                                data.cr_aplnt_applied_position,
                                data.cr_aplnt_experience,
                                data.cr_applicant_skill_1,
                                data.cr_applicant_skill_2,
                                data.cr_applicant_skill_3,
                                data.cr_applicant_skill_4,
                                data.cr_applicant_skill_5,
                                data.cr_applicant_skill_6,
                                data.cr_applicant_skill_7,
                                data.cr_applicant_skill_8,
                                data.cr_applicant_skill_9,
                                data.cr_applicant_skill_10,
                                data.cr_applicant_selection_status,
                                ])
        return response
# ================================================================================================
    except Exception as e :
        print('Exception careerregistredapplicantsexportcsv', e)  
        messages.error(request,'Exceptional Error Not Success Please Try Again',e) 
        all_positions = mguif_career_positions.objects.all()
        all_skills = mguif_career_position_skillset.objects.all()
        all_applicants = mguif_career_applicants.objects.all()
        contexts = {'all_positions':all_positions,'all_skills':all_skills,
                    'all_applicants':all_applicants} # Dictonary of all values
        return render (request,'admin/mguif_admin_shortlisted_applicants.html',contexts)  



def shortlistedapplicants(request):
    try:
        user_id = request.session.get('user_id')
        all_applicants = mguif_career_applicants.objects.filter(cr_applicant_selection_status='SELECTED').order_by('-id')
        contexts = {'all_applicants':all_applicants,'username':user_id} # Dictonary of all values
        return render (request,'admin/mguif_admin_shortlisted_applicants.html',contexts)
    except:
        user_id = request.session.get('user_id')
        all_applicants = mguif_career_applicants.objects.filter(cr_applicant_selection_status='SELECTED').order_by('-id')
        contexts = {'all_applicants':all_applicants,'username':user_id} # Dictonary of all values
        return render (request,'admin/mguif_admin_shortlisted_applicants.html',contexts)

def shortlistmailsend(request):
    try:
        user_id = request.session.get('user_id')
        if request.method == 'POST':
            
            cadidate_first_name = request.POST['email_applicant_firstname']
            cadidate_apply_position = request.POST['email_applicant_apply_position']
            cadidate_interview_date = request.POST['cadidate_interview_date']
            cadidate_reporting_time = request.POST['cadidate_reporting_time']
            cadidate_interview_time = request.POST['cadidate_interview_time']
            cadidate_interview_mode = request.POST['cadidate_interview_mode']
            cadidate_applicant_emailid = request.POST['email_applicant_emailid']
            #Reporting Time Converted to 24hr to 12hr==================================    
            time_in_24hr = datetime.strptime(cadidate_reporting_time, "%H:%M")
            time_in_12hr = time_in_24hr.strftime('%I:%M %p')
            cadidate_reporting_time = time_in_12hr
            #Time Converted to 24hr to 12hr END==================================
            #Interview Time Converted to 24hr to 12hr==================================    
            time_in_24hr = datetime.strptime(cadidate_interview_time, "%H:%M")
            time_in_12hr = time_in_24hr.strftime('%I:%M %p')
            cadidate_interview_time = time_in_12hr
            #Time Converted to 24hr to 12hr END==================================
            
            send_email_to_applicant(cadidate_first_name,cadidate_apply_position,cadidate_interview_date,cadidate_reporting_time,cadidate_interview_time,cadidate_interview_mode,cadidate_applicant_emailid)
            

            
            messages.success(request,'Successfully send the email to candidate')
            return redirect('careerapplicantstatus')

        else:
            print('POST Else shortlistmailsend')
            all_applicants = mguif_career_applicants.objects.all().order_by('-id')
            contexts = {'all_applicants':all_applicants,'username':user_id} # Dictonary of all values
            return render (request,'admin/mguif_admin_registred_applicants.html',contexts)
    
    
    except Exception as e:
        user_id = request.session.get('user_id')
        # Get the traceback as a string
        traceback_str = traceback.format_exc()
        print('traceback_str',traceback_str)
        # You can now log or use the traceback_str as needed
        print('Exceptional Error shortlistmailsend : ',e)
        messages.warning(request,'Exceptional Error shortlistmailsend contact Developer ')
        contexts = {'all_applicants':all_applicants,'username':user_id} # Dictonary of all values
        return render (request,'admin/mguif_admin_registred_applicants.html',contexts)

def hpcinterestview(request):
    try:
        all_interest = hpc_interest.objects.all()
        contexts = {'all_interest':all_interest}
        return render(request,'admin/mguif_admin_hpc_interest.html',contexts)
        

    except Exception as e :
        print('Exception as hpcinterestview', e)
        all_interest = hpc_interest.objects.all()
        contexts = {'all_interest':all_interest}
        return render(request,'admin/mguif_admin_hpc_interest.html',contexts)
    
def hpcinterestviewexportviewcsv(request):
    try:
# ==========================================METHOD 1======================================================
        # print('Hi')
        # response = HttpResponse(content_type = 'text/csv')
        # writer = csv.writer(response)
        # writer.writerow(['First Name','Middle Name','Last Name','Email ID','Mobile Number','Position Apply','Skill 1','Skill 2','Skill 3','Skill 4','Skill 5'])
        # details = mguif_career_applicants.objects.all().values_list('cr_aplnt_first_name','cr_aplnt_middle_name',
        #                                                             'cr_aplnt_last_name','cr_aplnt_email','cr_aplnt_mobile',
        #                                                             'cr_aplnt_apply_position_id__mguif_career_postion_name',
        #                                                             'cr_applicant_skill_1','cr_applicant_skill_2','cr_applicant_skill_3',
        #                                                             'cr_applicant_skill_4','cr_applicant_skill_5')
        # print('details', details)
        # for i in details:
        #     writer.writerow(i)
        # response['Content-Disposition'] = 'attachment; filename="CareerApplicantsList.csv"'
        # return(response)
# ================================================================================================

# ==========================================METHOD 2======================================================
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="HPC_Candidate_Interest_List.csv"'
        writer = csv.writer(response)
        writer.writerow(['Sl.No','First Name','Last Name','Course','Department','Area of Research','Year of Admission','Year of completion','Semester','Name of Mentor','Date of Birth','Email ID','Mobile Number','Address'])
        # retrieve data from the database
        my_data = hpc_interest.objects.all()
        # add serial numbers to each row
        for i, data in enumerate(my_data, start=1):
            writer.writerow([i, data.first_name, 
                                data.last_name,
                                data.course,
                                data.department,
                                data.area_of_research,
                                data.year_of_admission,
                                data.year_of_completion,
                                data.semester,
                                data.name_of_menter,
                                data.date_of_birth,
                                data.email,
                                data.mobile,
                                data.address,
                                ])
        return response
# ================================================================================================
    except Exception as e :
        print('Exception hpcinterestviewexportviewcsv', e)   
        all_interest = hpc_interest.objects.all()
        contexts = {'all_interest':all_interest}
        return render(request,'admin/mguif_admin_hpc_interest.html',contexts) 
     

def mguifadminlogin(request):
    try:
        if request.method == 'POST':  
            usr_nme = request.POST['usrname']
            usr_pswd = request.POST['usrpswd']
            if mguif_admin_users.objects.filter(username=usr_nme).exists():
                user_password = mguif_admin_users.objects.get(username=usr_nme).password
                if user_password == usr_pswd:
                    user_status = mguif_admin_users.objects.get(username=usr_nme).is_active
                    if user_status == 0:
                        print('Permission Denied By Super Admin, user_status == 0')
                        messages.error(request,'Permission Denied By Super Admin')
                        return render(request,'admin/mguif_admin_login.html')
                    else:
                        print('Existing User')
                        request.session['user_id'] = usr_nme
                        # return render(request,'admin/mguif_admin_home.html')
                        return redirect('adminhome')
                else:
                    print('Password Error')
                    messages.error(request,'Password Error') 
                    return render(request,'admin/mguif_admin_login.html')
            else:
                print('User Not Exist, Contact Your Administrator')
                messages.error(request,'User Not Exist,Contact Your Administrator')
                user_nme = mguif_admin_users.objects.get(username=usr_nme).username
                print('User Name', user_nme)
                return render(request,'admin/mguif_admin_login.html')
        else:
            print('mguifadminlogin Else')
            return render(request,'admin/mguif_admin_login.html')
    except Exception as e :
        print('Exception mguifadminlogin', e)
        return render(request,'admin/mguif_admin_login.html')


def mguiftenders(request):
    try:
        user_id = request.session.get('user_id')
        if user_id != None:
            if 'btn_add_tender' in request.POST:
                tender_tittle = request.POST['tendertittle'].strip()
                tender_type = request.POST['tendertype'].strip()
                tender_ref_number = request.POST['tenderrefnumber'].strip()
                tender_brief = request.POST['tenderbrief'].strip()
                tender_start_date = request.POST['tenderstartdate'].strip()
                tender_end_date = request.POST['tenderenddate'].strip()
                # tender_file = request.POST['tenderfile']
                ternder_status = request.POST['ternderstatus'].strip()

                # =============NOTIFICATION FILE UPLOAD=====================
                if 'tenderfile' in request.FILES:
                    tender_notification_file = request.FILES['tenderfile']
                    tender_notification_file_name = request.FILES['tenderfile'].name
                    tender_notification_file_extention = tender_notification_file_name.split('.')
                    tender_notification_file_new_name = tender_type+'_'+tender_tittle+'.'+tender_notification_file_extention[-1]
                    fs = FileSystemStorage(location='media/tenders') #Location is useed to define a folder to save file inside the media folder
                    tender_file_url = fs.save(tender_notification_file_new_name, tender_notification_file)
                    tender_file_url = fs.base_location+'/'+tender_file_url #URl Retriving for DB Storing .baseurl is an inbuilt function
                    print('CV_File URL :',tender_file_url,'\n')
                else:
                    cv_file = 'cv_file is not uploaded'
                    tender_file_url = 'cv_file is not uploaded' #In Exceptional case of file e Copy file URL not Found, It is not uploaded by user so we pass the string 'File is not upload by user'
                    print('Else cv_file not uploaded')
                # =============NOTIFICATION FILE UPLOAD END=====================
                    
                new_tender = mguif_tenders.objects.create(tender_tittle=tender_tittle,tender_type=tender_type,tender_ref_number=tender_ref_number,
                                                          tender_brief=tender_brief,tender_start_date=tender_start_date,tender_end_date=tender_end_date,
                                                          tender_notification_file=tender_file_url,tender_status=ternder_status,tender_delete_status='0')
                messages.success(request,'Successfully add the Tender information...')
                contexts = {'username':user_id}
                print('Try mguiftenders btn_add_tender post')
                print('tender_tittle : ',tender_tittle)
                return redirect('mguiftenders')
                # return render(request,'admin/mguif_admin_tenders.html',contexts)
            elif 'btn_edit_tender' in request.POST:
                tender_tittle_edit = request.POST['tendertittle_edit']
                tender_type_edit = request.POST['tendertype_edit']
                tender_ref_number_edit = request.POST['tenderrefnumber_edit']
                tender_brief_edit = request.POST['tenderbrief_edit']
                tender_start_date_edit = request.POST['tenderstartdate_edit']
                tender_end_date_edit = request.POST['tenderenddate_edit']
                # tender_file = request.POST['tenderfile_edit']
                ternder_status_edit = request.POST['ternderstatus_edit']
                tenderid_edit = request.POST['tenderid_edit']
                if 'tenderfile_edit' in request.FILES:
                    tender_file_info = mguif_tenders.objects.get(id=tenderid_edit)
                    tender_file_url = tender_file_info.tender_notification_file
                    tender_file_name = tender_file_url.split('/') #we need to split the url to get the name of the file
                    tender_file_name = tender_file_name[-1] #last part after / it is name of the file -1 is using for getting the last part of the url
                    print('tender_file_name',tender_file_name,'\n')
                    fs = FileSystemStorage(location='media/tenders') #Location is useed to define a folder to save file inside the media folder
                    fs.delete(tender_file_name)
                    print('Sucessfully Delete the file from media')
                    print('===================FILE DELETE END========================\n')
                    edit_tender_notification_file = request.FILES['tenderfile_edit']
                    edit_tender_notification_file_name = request.FILES['tenderfile_edit'].name
                    edit_tender_notification_file_extention = edit_tender_notification_file_name.split('.')
                    edit_tender_notification_file_new_name = tender_type_edit+'_'+tender_tittle_edit+'.'+edit_tender_notification_file_extention[-1]
                    fs = FileSystemStorage(location='media/tenders') #Location is useed to define a folder to save file inside the media folder
                    edit_tender_file_url = fs.save(edit_tender_notification_file_new_name, edit_tender_notification_file)
                    edit_tender_file_url = fs.base_location+'/'+edit_tender_file_url #URl Retriving for DB Storing .baseurl is an inbuilt function
                    print('Sucessfully add the new file of tender to media :',edit_tender_file_url)
                    print('===================FILE ADD END========================\n')
                    edit_tender = mguif_tenders.objects.get(id=tenderid_edit)
                    edit_tender.tender_tittle = tender_tittle_edit
                    edit_tender.tender_type = tender_type_edit
                    edit_tender.tender_ref_number = tender_ref_number_edit
                    edit_tender.tender_brief = tender_brief_edit
                    edit_tender.tender_start_date = tender_start_date_edit
                    edit_tender.tender_end_date = tender_end_date_edit
                    edit_tender.tender_notification_file = edit_tender_file_url
                    edit_tender.tender_status = ternder_status_edit
                    edit_tender.save()
                    print('Sucessfully Edit the DATA IN DB')
                    print('===================DATA EDITED END========================\n')
                    messages.success(request,'Successfully edited the tender information...')
                    return redirect('mguiftenders')
                else:
                    edit_tender = mguif_tenders.objects.get(id=tenderid_edit)
                    edit_tender.tender_tittle = tender_tittle_edit
                    edit_tender.tender_type = tender_type_edit
                    edit_tender.tender_ref_number = tender_ref_number_edit
                    edit_tender.tender_brief = tender_brief_edit
                    edit_tender.tender_start_date = tender_start_date_edit
                    edit_tender.tender_end_date = tender_end_date_edit
                    edit_tender.tender_status = ternder_status_edit
                    edit_tender.save()
                    print('No file for edit only data in DB is edited')
                    print('===================DATA EDITED END========================\n')
                    messages.success(request,'Successfully edited the tender information...')
                    return redirect('mguiftenders')
            elif 'btn_delete_tender' in request.POST:
                delete_tender_id = request.POST['deletetenderid']
                delete_tender = mguif_tenders.objects.get(id=delete_tender_id)
                delete_tender.tender_delete_status = 1
                delete_tender.save()
                messages.success(request,'Successfully delete the tender..')
                print('Try mguiftenders btn_delete_tender delete_tender_id',delete_tender_id)
                return redirect('mguiftenders')
            else:
                print('\nTry mguiftenders Else')
                new_tender_id = mguif_tenders.objects.order_by('-id').values('id').first()
                if new_tender_id:
                    last_row_id = new_tender_id['id']+1
                else:
                    last_row_id = 1
                all_tenders = mguif_tenders.objects.all().exclude(tender_delete_status=1). order_by('-tender_added_date_time')
                startdate = all_tenders[0].tender_start_date
                print('startdate',startdate)
                contexts = {'username':user_id,'last_row_id':last_row_id,'all_tenders':all_tenders}
                return render(request,'admin/mguif_admin_tenders.html',contexts)
        else:
            print('session value not geting redirect to 404 page')
            return redirect('404')
    except Exception as e:
        user_id = request.session.get('user_id')
        # Get the traceback as a string
        traceback_str = traceback.format_exc()
        print('traceback_str',traceback_str)
        # You can now log or use the traceback_str as needed
        contexts = {'username':user_id}
        print('Exceptional Error mguiftenders : ',e)
        return render(request,'admin/mguif_admin_tenders.html',contexts)
        
    
def page_not_found(request):
    try:
        print('Page Not Found')
        return render(request, 'site/error.html')
    except Exception as e:
        print('Exception page_not_found',e)
        return render(request, 'site/error.html')
    


def pptflip(request):
    try:
        user_id = request.session.get('user_id')
        if request.method == 'POST':
            files_count = len(request.FILES.getlist('ppt_files[]'))
            print("Number of files uploaded:", files_count)
            if files_count == 0:
                messages.error(request, 'Please select at least 1 image')
                return redirect('pptflip')
            else:
                for ppt_file in request.FILES.getlist('ppt_files[]'):
                    original_img = Image.open(ppt_file)
                    # Flip the original image horizontally
                    horz_img = original_img.transpose(method=Image.FLIP_LEFT_RIGHT)
                    # Save modified presentation in media folder
                    # media_folder = settings.MEDIA_ROOT
                    new_file_name = "Flipped_" + ppt_file.name  # Use a unique name for each flipped image
                    # new_file_path = os.path.join(media_folder, new_file_name)
                    # download_folder = os.path.expanduser('~') + '/Pictures/Fliped Images'  # Get the path to the download folder
                    download_folder = r'E:\Fliped Images'

                    print(os.path.expanduser('~'))
                    # print("Total request size:", request.META.get('CONTENT_LENGTH'))

                    # Check if the folder exists, if not, create it
                    if not os.path.exists(download_folder):
                        os.makedirs(download_folder)
                    new_file_name = "Flipped_" + ppt_file.name  # Use a unique name for each flipped image
                    new_file_path = os.path.join(download_folder, new_file_name)  # Use the download folder instead of the media folder
                    horz_img.save(new_file_path)
                    # Close the file object
                    original_img.close()
                    horz_img.close()
                messages.success(request, f'Successfully flipped {files_count} images')
                return redirect('pptflip')
        else:
            print('==POST ELSE pptflip==')
            contexts = {'username':user_id}
            return render(request, 'admin/ppt_flip.html',contexts)

    except Exception as e:
        print(f"Error processing presentation: {e}")  # Log the error for debugging
        # return HttpResponse("Failed to process the presentation.")
        messages.error(request,'Exception error contact developer')
        contexts = {'username':user_id}
        return render(request, 'admin/ppt_flip.html',contexts)
            
    

def mguifadmin3(request):
    return HttpResponse("Hello World")





