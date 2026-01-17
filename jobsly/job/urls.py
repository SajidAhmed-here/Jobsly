"""
URL configuration for jobsly project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from .views import register,login,home, job_details,logout,profile, addnewcompany,add_job
from django.contrib import admin
from django.urls import path,include
from .views import view_all_jobs,view_job_applications,applicant_details
from .views import view_all_applications,base,add_category,change_password,forgetpassword
from .views import resetpassword,delete_job,delete_application

urlpatterns = [
    path('', base, name='base'),
    path('forgetpassword/', forgetpassword, name='forgetpassword'),
    path('resetpassword/', resetpassword, name='resetpassword'),
    path('register/', register, name='register'),
    path('login/', login, name='login'),
    path('home/', home, name='home'),
    path("delete_job/<int:id>/", delete_job, name="delete_job"),
    path("delete_application/<int:id>/", delete_application, name="delete_application"),

    path('job_details/<slug:slug>/',  job_details, name='details'),
    path('logout/',logout, name='logout'),
    path('profile/<int:user_id>/', profile,name="profile"),
    path('add_company/', addnewcompany, name='add_company'),
    path('add_job/', add_job, name='add_job'),
    path('view_all_jobs/', view_all_jobs, name='view_all_jobs'),
    path('job_applications/<slug:slug>/', view_job_applications, name='view_job_applications'),
    path('applicant_details<int:id>/',applicant_details,name='applicant_details'),
    path('add_category/', add_category, name='add_category'),
    path('change_password/',change_password,name="change_password"),
    path('view_applications/<int:user_id>/',view_all_applications,name="view_applications"),
]
