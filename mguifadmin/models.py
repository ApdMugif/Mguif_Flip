from django.db import models

# Create your models here.

class mguif_admin_users(models.Model):
    username = models.CharField(max_length = 100, null=True)
    password = models.CharField(max_length = 100, null=True)
    email = models.EmailField(max_length=150)
    last_login = models.CharField(max_length = 100, null=True)
    is_superuser = models.IntegerField(null=True)
    is_staff =  models.IntegerField(null=True)
    is_active = models.IntegerField(null=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = 'mguif_admin_users'

class mguif_career_positions(models.Model):
    mguif_career_postion_name = models.CharField(max_length = 200, null=True)
    mguif_career_postion_status = models.CharField(max_length = 200, null=True)
    class Meta:
        db_table = 'mguif_career_positions'

class mguif_career_position_skillset(models.Model):
    mguif_career_position_id = models.ForeignKey(mguif_career_positions,on_delete=models.CASCADE)
    mguif_career_position_skillset = models.CharField(max_length = 200, null=True)
    mguif_career_position_skillset_status = models.CharField(max_length = 200, null=True)
    class Meta:
        db_table = 'mguif_career_position_skillset'

class mguif_tenders(models.Model):
    tender_tittle = models.CharField(max_length = 200, null=True)
    tender_type = models.CharField(max_length = 50, null=True)
    tender_ref_number = models.CharField(max_length = 100, null=True)
    tender_brief = models.CharField(max_length = 300, null=True)
    tender_start_date = models.DateField(null=True)
    tender_end_date = models.DateField(null=True)
    tender_notification_file = models.CharField(max_length = 300, null=True)
    tender_status = models.CharField(max_length = 50, null=True)
    tender_delete_status = models.IntegerField(null=True)
    tender_added_date_time = models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = 'mguif_tenders'









# class mguif_career_applicants(models.Model):
#     mguif_career_postion_name = models.CharField(max_length = 200, null=True)
#     mguif_career_postion_status = models.CharField(max_length = 200, null=True)
#     class Meta:
#         db_table = 'mguif_career_positions'

