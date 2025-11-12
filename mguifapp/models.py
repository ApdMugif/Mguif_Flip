from django.db import models
from mguifadmin.models import mguif_career_positions

# Create your models here.

class mguif_users(models.Model):
    username = models.CharField(max_length = 100, null=True)
    password = models.CharField(max_length = 100, null=True)
    email = models.EmailField(max_length=150)
    last_login = models.CharField(max_length = 100, null=True)
    is_staff =  models.IntegerField(null=True)
    is_active = models.IntegerField(null=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = 'mguif_users'

class skd_user_profile(models.Model):
    skd_usr_id = models.IntegerField(null=True) #Forign Key from Users
    skd_usr_course_id = models.IntegerField(null=True) #Forign Key from skd_programmes
    skd_usr_mob = models.CharField(max_length = 10,null=True) #user id comes from auth_user table
    skd_usr_salutation= models.CharField(max_length = 10, null=True) #New
    skd_usr_firstname = models.CharField(max_length = 100, null=True) #New
    skd_usr_secondname = models.CharField(max_length = 100, null=True) #New
    skd_usr_thirdname = models.CharField(max_length = 100, null=True) #New
    skd_usr_gender = models.CharField(max_length = 15, null=True) #New
    skd_usr_designation = models.CharField(max_length = 100, null=True) #New
    skd_usr_firm = models.CharField(max_length = 100, null=True) #New
    skd_usr_address = models.CharField(max_length = 500, null=True) #New
    class Meta:
        db_table = 'skd_user_profile'

class skd_programmes(models.Model):
    skd_course_name = models.CharField(max_length = 100, null=True)
    skd_course_fee = models.IntegerField(null=True)
    skd_course_partner = models.CharField(max_length = 300, null=True)
    class Meta:
        db_table = 'skd_programmes'

class mguif_career_applicants(models.Model):
    cr_aplnt_application_id = models.CharField(max_length = 20, null=True)
    cr_aplnt_first_name = models.CharField(max_length = 100, null=True)
    cr_aplnt_middle_name = models.CharField(max_length = 100, null=True)
    cr_aplnt_last_name = models.CharField(max_length = 100, null=True)
    cr_aplnt_email = models.CharField(max_length = 100, null=True)
    cr_aplnt_mobile = models.BigIntegerField(null=True)
    cr_aplnt_dob = models.DateField(null=True, blank=True)
    cr_aplnt_gender = models.CharField(max_length = 15,null=True)
    cr_aplnt_experience = models.CharField(max_length = 15,null=True)
    # cr_aplnt_apply_position_id = models.ForeignKey(mguif_career_positions,on_delete=models.CASCADE)
    cr_aplnt_applied_position = models.CharField(max_length = 100, null=True)
    cr_aplnt_cv_url = models.CharField(max_length = 100, null=True)
    cr_aplnt_cover_letter_url = models.CharField(max_length = 100, null=True)
    cr_applicant_skill_1 = models.CharField(max_length=100, null=True)
    cr_applicant_skill_2 = models.CharField(max_length=100, null=True)
    cr_applicant_skill_3 = models.CharField(max_length=100, null=True)    
    cr_applicant_skill_4 = models.CharField(max_length=100, null=True)
    cr_applicant_skill_5 = models.CharField(max_length=100, null=True)
    cr_applicant_skill_6 = models.CharField(max_length=100, null=True)
    cr_applicant_skill_7 = models.CharField(max_length=100, null=True)
    cr_applicant_skill_8 = models.CharField(max_length=100, null=True)
    cr_applicant_skill_9 = models.CharField(max_length=100, null=True)
    cr_applicant_skill_10 = models.CharField(max_length=100, null=True)
    # cr_applicant_applied_date_time = models.DateTimeField(auto_now=True, null=True)
    cr_applicant_applied_date_time = models.DateTimeField(null=True)
    cr_applicant_selection_status = models.CharField(max_length=50, null=True)
    
    class Meta:
        db_table = 'mguif_career_applicants'




class hpc_interest(models.Model):
    first_name = models.CharField(max_length = 100, null=True)
    last_name = models.CharField(max_length = 100, null=True)
    course = models.CharField(max_length = 100, null=True)
    department = models.CharField(max_length = 100, null=True)
    area_of_research = models.CharField(max_length = 100, null=True)
    year_of_admission = models.IntegerField(null=True)
    year_of_completion = models.IntegerField(null=True)
    semester = models.IntegerField(null=True)
    name_of_menter = models.CharField(max_length = 100, null=True)
    date_of_birth = models.CharField(max_length = 100, null=True)
    email = models.EmailField(max_length = 100, null=True)
    mobile = models.BigIntegerField(null=True)
    address = models.CharField(max_length = 200, null=True)
    
    class Meta:
        db_table = 'hpc_interest'


