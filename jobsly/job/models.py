from django.db import models
from autoslug import AutoSlugField
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator

from django.contrib.auth.models import AbstractUser
class Passwordresetcode(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='resetcodes')
    code=models.CharField(max_length=6)
    created_at=models.DateTimeField(auto_now_add=True)
    def is_valid(self):
        from django.utils import timezone
        expired = timezone.now() < self.created_at + timezone.timedelta(minutes=15)
        if expired:
            self.delete()
            return False
        return True
class Category(models.Model):
    class Meta:
        verbose_name_plural = "categories"
    name = models.CharField(max_length=100)
    slug=AutoSlugField(populate_from='name', unique=True,null=True)
    def __str__(self):
        return self.name


class Company(models.Model):
    class Meta:
        verbose_name_plural = "companies"
    employer = models.ForeignKey('CustomUser', on_delete=models.CASCADE, related_name='companies')
    name = models.CharField(max_length=200)
    slug=AutoSlugField(populate_from='name', unique=True,null=True)
    description = models.TextField()
    def __str__(self):
        return self.name
class CustomUser(AbstractUser):
    email=models.EmailField(unique=True)
    is_employer = models.BooleanField(default=False)
    is_job_seeker = models.BooleanField(default=False)
    slug=AutoSlugField(populate_from='username', unique=True,null=True)
    def __str__(self):
        return self.username
    
class Job(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='categoryjobs')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='companyjobs')
    title = models.CharField(max_length=200)
    slug=AutoSlugField(populate_from='title', unique=True,null=True)
    experience_required = models.IntegerField(default=0,blank=True,null=True)
    description = models.TextField()
    created_by=models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name='jobs')
    location = models.CharField(max_length=100)
    posted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2,default=0.00)
    def __str__(self):
        return self.title
def get_directory_name(instance, filename):
    return f"resumes/{instance.applicant.username}/{filename}"
    
class Application(models.Model):
    choices=[
        ('applied', 'Applied'),
        ('under_review', 'Under Review'),
        ('offered', 'Offered'),
        ('rejected', 'Rejected'),
    ]
    gender_choices=[
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'), 
    ]
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    applicant = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='allapplications')
    name= models.CharField(max_length=200)
    email= models.EmailField()
    address= models.CharField(max_length=300)
    age= models.IntegerField(validators=[MinValueValidator(18), MaxValueValidator(65)])
    gender= models.CharField(max_length=10, choices=gender_choices, null=False, blank=False)
    phone_number= models.CharField(max_length=11)
    resume = models.FileField(upload_to=get_directory_name)
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=choices, default='applied')

    
    def __str__(self):
        return f"{self.applicant.username} - {self.job.title}"

