from django.core.mail import send_mail,EmailMessage
from django.conf import settings

# from django.views.decorators.async import async


def send_forget_password_mail(email,token):
    subject = 'Your forget password link'
    message =  f'hi click on the link to reset the password http://127.0.0.1:8000/newpswd/{token}'
    email_from = settings.EMAIL_HOST_USER
    recipient_list = [email]
    send_mail(subject,message,email_from,recipient_list)
    return True


def send_otp_mail_verification(email,otp):
    subject = 'Your OTP Verification'
    message =  f'Your OTP is :{otp}'
    email_from = settings.EMAIL_HOST_USER
    recipient_list = [email]
    send_mail(subject,message,email_from,recipient_list)
    return True

def send_success_apply_career(user_email,user_name,user_application_number):
    try:
        print ('Initiated sending confirm email')
        subject = 'Succesfully submitted your application to MGUIF'
        matter = f'Thank you for your application. Applicant ID: "{user_application_number}" \n \n' #\n For New Line
        regards = f'Regards,\nMGUIF TEAM'
        message =  f'Hi, {user_name}\n \n{matter}\n{regards}'
        email_from = settings.EMAIL_HOST_USER
        recipient_list = [user_email]
        # bcc_list = ['apdmguif@gmail.com','nermguif@gmail.com','cremguif@gmail.com','hr@mguif.com',]  # Add your BCC email addresses here
        bcc_list = ['apdmguif@gmail.com']  # Add your BCC email addresses here
        email = EmailMessage(subject, message, email_from, recipient_list, bcc=bcc_list)
        email.send()
        print ('Succesfully send email notification')
        return True
    except Exception as e:

        print ('Exception from helpers-->send_success_apply_career (Function) : Not possible to send email notification',e)


# ================IF ADMIN NEEDS TO SEND SORTLIST CADIDATE FOR INTERVIEW CALL TO USER=============================
def send_email_to_applicant(cadidate_first_name,cadidate_apply_position,cadidate_interview_date,cadidate_reporting_time,cadidate_interview_time,cadidate_interview_mode,cadidate_applicant_emailid):
    try:
        subject = 'First Round Interview Call Letter from MGUIF'
        matter = f'''\nGreetings from MGU Innovation Foundation...

You have been shortlisted for the first round interview, to the post of {cadidate_apply_position} as per the notification.
                        
Interview Date              : {cadidate_interview_date}
Interview time              : {cadidate_interview_time} (IST)
Interview Mode             : {cadidate_interview_mode}

Link : https://meet.google.com/tix-kiup-myv


Note : Please be available on time

\n'''

        regards = f'Thanks Regards,\nHR,\nMGU Innovation Foundation (MGUIF)\nMG University Campus, Kottayam, Kerala\nTel Ph: 04812992684'
        note = f'Note : If you have any queries, please feel free to contact us'
        message = f'Dear {cadidate_first_name},\n{matter}\n{regards}\n{note}'
        email_from = settings.EMAIL_HOST_USER
        recipient_list = [cadidate_applicant_emailid]
        # recipient_list = ['cremguif@gmail.com']
        # bcc_list = ['apdmguif@gmail.com','cremguif@gmail.com','hr@mguif.com','nermguif@gmail.com']  # Add your BCC email addresses here
        # bcc_list = ['apdmguif@gmail.com','hr@mguif.com']  # Add your BCC email addresses here
        bcc_list = ['apdmguif@gmail.com','cremguif@gmail.com']  # Add your BCC email addresses here
        email = EmailMessage(subject, message, email_from, recipient_list, bcc=bcc_list)
        email.send()
        print('Successfully sent email notification')
        return True
    except Exception as e:
        print ('Exception from helpers-->send_corparate_credentials function : Not possible to send email notification',e)
# ================IF ADMIN NEEDS TO SEND HPC USER CREDENTIALS TO USER END=============================
# # ================IF ADMIN NEEDS TO SEND SORTLIST CADIDATE FOR INTERVIEW CALL TO USER=============================
# def send_email_to_applicant(cadidate_first_name,cadidate_apply_position,cadidate_interview_date,cadidate_reporting_time,cadidate_interview_time,cadidate_interview_mode,cadidate_applicant_emailid):
#     try:
#         subject = 'First Round Interview Call Letter from MGUIF'
#         matter = f'''\nGreetings from MGU Innovation Foundation...

# You have been shortlisted for the first round interview, to the post of {cadidate_apply_position} as per the notification.
                        
# Interview Date              : {cadidate_interview_date}
# Reporting time             : {cadidate_reporting_time} (IST)
# Interview time              : {cadidate_interview_time} (IST)
# Interview Mode             : {cadidate_interview_mode}

# Link : https://meet.google.com/gfb-bohg-xek

# \n'''

#         regards = f'Thanks Regards,\nHR,\nMGU Innovation Foundation (MGUIF)\nMG University Campus, Kottayam, Kerala\nTel Ph: 04812992684'
#         note = f'Note : If you have any queries, please feel free to contact us'
#         message = f'Dear {cadidate_first_name},\n{matter}\n{regards}\n{note}'
#         email_from = settings.EMAIL_HOST_USER
#         # recipient_list = [cadidate_applicant_emailid]
#         recipient_list = ['cremguif@gmail.com']
#         # bcc_list = ['apdmguif@gmail.com','cremguif@gmail.com','hr@mguif.com','nermguif@gmail.com']  # Add your BCC email addresses here
#         # bcc_list = ['apdmguif@gmail.com','hr@mguif.com']  # Add your BCC email addresses here
#         bcc_list = ['apdmguif@gmail.com']  # Add your BCC email addresses here
#         email = EmailMessage(subject, message, email_from, recipient_list, bcc=bcc_list)
#         email.send()
#         print('Successfully sent email notification')
#         return True
#     except Exception as e:
#         print ('Exception from helpers-->send_corparate_credentials function : Not possible to send email notification',e)
# # ================IF ADMIN NEEDS TO SEND HPC USER CREDENTIALS TO USER END=============================
