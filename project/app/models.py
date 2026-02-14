from django.db import models
from django.contrib.auth.models import AbstractUser

class Coustomusermodel(AbstractUser):
    ROLE=[
        ('Job Seeker','Job Seeker'),
        ('Recruiter','Recruiter')
    ]
    user_type=models.CharField(choices=ROLE,max_length=100,null=True)

    def __str__(self):
        return self.user_type
    
class Profile(models.Model):
    user=models.OneToOneField(Coustomusermodel,on_delete=models.CASCADE,null=True)
    skills=models.CharField(max_length=100,null=True)
    experience=models.CharField(max_length=100,null=True)
    resume=models.FileField(upload_to='file/',null=True)
    
    def __str__(self):
        return self.user
  
class Job(models.Model):
    title=models.CharField(max_length=100,null=True)
    company_name=models.CharField(max_length=100,null=True)
    description=models.TextField(max_length=100,null=True)  
    salary=models.IntegerField(null=True)
    location=models.CharField(max_length=100,null=True)
    posted_by=models.ForeignKey(Coustomusermodel,on_delete=models.CASCADE,null=True,related_name='job')
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.title}--{self.company_name}'

class Application(models.Model):
    job=models.ForeignKey(Job,on_delete=models.CASCADE,null=True,related_name='application')
    applicant=models.ForeignKey(Coustomusermodel,on_delete=models.CASCADE,null=True,related_name='application')
    cover_letter=models.TextField(null=True)
    applied_on=models.DateTimeField(auto_now_add=True)

