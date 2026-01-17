import email
from django.shortcuts import render
from django.contrib.auth.forms import AuthenticationForm
from .models import CustomUser, Company, Job, Application, Category
from django.contrib.auth import authenticate, login as auth_login,logout as auth_logout
from django.shortcuts import redirect
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .forms import Companyform, CustomUserChangeForm,jobform,Categoryform
from .utils import send_application_status_email,send_registration_email,send_application_confirmation_email
from django.contrib.auth.forms import UserChangeForm,PasswordChangeForm
from .utils import codeemail
from django.contrib.auth import update_session_auth_hash
from .models import Passwordresetcode
from django.core.paginator import Paginator

from .forms import Applicationform, CustomUserCreationForm
def delete_application(request, id):
    try:
        application = Application.objects.get(id=id)
        application.delete()
        messages.success(request, 'Application deleted successfully.')
        return redirect('view_all_jobs')
    except Application.DoesNotExist:
        messages.error(request, 'Application not found.')
    return redirect('view_job_applications', slug=application.job.slug)
def delete_job(request, id):
    try:
        job = Job.objects.get(id=id, created_by=request.user)
        job.delete()
        messages.success(request, 'Job deleted successfully.')
    except Job.DoesNotExist:
        messages.error(request, 'Job not found or you do not have permission to delete this job.')
    return redirect('view_all_jobs')
def forgetpassword(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            user = CustomUser.objects.get(email=email)
            import random
            code = str(random.randint(100000, 999999))
            Passwordresetcode.objects.create(user=user, code=code)
            codeemail(user, code)
            request.session['reset_user_id'] = user.id
            messages.success(request, 'Password reset code sent to your email.')
            return redirect('resetpassword')
        except CustomUser.DoesNotExist:
            messages.error(request, 'No user found with this email.')
    return render(request, 'forgetpassword.html')
def resetpassword(request):
    user_id = request.session.get('reset_user_id')
    if not user_id:
        messages.error(request, 'Session expired. Please try again.')
        return redirect('forgetpassword')
    user = CustomUser.objects.get(id=user_id)
    username=user.username
    email=user.email
    if request.method == 'POST':
        code = request.POST.get('code')
        password= request.POST.get('password')
        password2= request.POST.get('password2')
        if password != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'resetpassword.html')
        try:

            reset_code = Passwordresetcode.objects.filter(user=user, code=code).latest('created_at')
            if reset_code.is_valid():
                user.set_password(password)
                user.save()
                del request.session['reset_user_id']
                messages.success(request, 'Password reset successful. You can now log in.')
                return redirect('login')
            else:
                messages.error(request, 'Reset code has expired.')
        except Passwordresetcode.DoesNotExist:
            messages.error(request, 'Invalid reset code.')
            return render(request, 'resetpassword.html')
    return render(request, 'resetpassword.html', {'email': email,'username':username})
        

def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  
            messages.success(request, 'Your password was successfully updated!')
            return redirect('profile', user_id=request.user.id)
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'change_password.html', {'form': form})
def base(request):
    return render(request, 'base.html')
def home(request):
    categories= Category.objects.all()
    companies= Company.objects.all()
    locations = Job.objects.values_list('location', flat=True).distinct()
    jobs = Job.objects.all()
    search_query = request.GET.get('search', '')
    company_name = request.GET.get('company', '')
    location = request.GET.get('location', '')
    category = request.GET.get('category', '')
    min_experience=request.GET.get('min_experience','')
    max_experience=request.GET.get('max_experience','')
    min_salary=request.GET.get('min_salary','')
    max_salary=request.GET.get('max_salary','')
    if category:
        jobs= Category.objects.get(name=category).categoryjobs.all()
    if min_experience:
        jobs=jobs.filter(experience_required__gte=int(min_experience))
    if max_experience:
        jobs=jobs.filter(experience_required__lte=int(max_experience))
        
    if search_query:
        jobs = jobs.filter(Q(title__icontains=search_query) | Q(description__icontains=search_query)
                           | Q(company__name__icontains=search_query)| Q(location__icontains=search_query)|
                           Q(salary__icontains=search_query)| Q(category__name__icontains=search_query))   
      
    if company_name:
            jobs = jobs.filter(company__name=company_name)
    if location:
            jobs = jobs.filter(location__iexact=location)
    if min_salary:
            jobs = jobs.filter(salary__gte=min_salary)
    if max_salary:
            jobs = jobs.filter(salary__lte=max_salary)

    if request.user.is_authenticated and request.user.is_employer:
     jobs = jobs.filter(created_by=request.user)
    paginator = Paginator(jobs, 2)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    if min_salary:
        jobs=jobs.filter(salary__gte=int(min_salary))
    if max_salary:
        jobs=jobs.filter(salary__lte=int(max_salary))
    

      
        
    
    return render(request, 'home.html', {'jobs': jobs,'companies': companies, 'locations': locations,
                                         'search_query': search_query, 'selected_company': company_name, 
                                         'selected_location': location,
                                            'selected_category': category,
                                            'categories': categories,
                                            'min_experience':min_experience,
                                            'max_experience':max_experience,
                                            'page_obj': page_obj,
                                            'min_salary':min_salary,
                                            'max_salary':max_salary
                                         
                                         })

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            user= authenticate(username=form.cleaned_data['username'],
                               password=form.cleaned_data['password1'])
            if user is not None:
                auth_login(request, user)
                messages.success(request, 'Registration successful.')
                send_registration_email(user)
                return redirect('home')
        else:
            return render(request, 'register.html', {'form': form})
    form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})
def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid(): 
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth_login(request, user)
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password.')
        
    form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

@login_required
def job_details(request, slug):
    job = Job.objects.get(slug=slug)
    application=Application.objects.all()
    if application.filter(job=job, applicant=request.user).exists():
        messages.info(request, 'You have already applied for this job.')
        return redirect('home')
    if request.method == 'POST':
        form = Applicationform(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()
            send_application_confirmation_email(application)
            messages.success(request, 'Your application has been submitted successfully.')
            return redirect('home')
        
    else:
         form=Applicationform()
    return render(request, 'job_details.html', {'job': job, 'form': form})
def logout(request):
    auth_logout(request)
    return redirect('home')
@login_required
def profile(request, user_id):
    user = CustomUser.objects.get(id=user_id)
    form=CustomUserChangeForm(instance=request.user)
    is_seeker=user.is_job_seeker
    if request.method=='POST':
        form=CustomUserChangeForm(request.POST,instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('profile', user_id=user.id)
        

    applications = user.allapplications.all()
    return render(request, 'profile.html', {'user': user, 'applications': 
                                            applications,'form':form, 'is_seeker': is_seeker})

@login_required
def addnewcompany(request):
    if request.method == 'POST':
        company=Company.objects.all()
        if company.filter(employer=request.user).exists():
            messages.error(request, 'You have already added this company.')
            return redirect('view_all_jobs')
        form = Companyform(request.POST)
        if form.is_valid():
            company = form.save(commit=False)
            company.employer = request.user
            company.save()
            messages.success(request, 'Company added successfully.')
            return redirect('view_all_jobs')
        else:
            messages.error(request, 'An error has occurred. Please try again.')
    else:
        form = Companyform()
    return render(request, 'add_company.html', {'form': form})
@login_required
def add_job(request):
    if request.method == 'POST':
        form = jobform(request.POST, user=request.user)
        if form.is_valid():
            job=form.save(commit=False)
            job.created_by=request.user
            job.save()
            messages.success(request, 'Job added successfully.')
            return redirect('view_all_jobs')
        else:
            messages.error(request, 'An error has occurred. Please try again.')
    else:
        form = jobform(user=request.user)
    return render(request, 'add_job.html', {'form': form})
@login_required
def view_all_jobs(request):
    categories= Category.objects.all()
    companies= Company.objects.all()
    locations = Job.objects.values_list('location', flat=True).distinct()
    jobs = Job.objects.filter(created_by=request.user)
    search_query = request.GET.get('search', '')
    company_name = request.GET.get('company', '')
    location = request.GET.get('location', '')
    salary = request.GET.get('salary', '')
    category = request.GET.get('category', '')
    min_salary=request.GET.get('min_salary','')
    max_salary=request.GET.get('max_salary','')
    min_experience=request.GET.get('min_experience','')
    max_experience=request.GET.get('max_experience','')
    if category:
        jobs= Category.objects.get(name=category).categoryjobs.all()
    if min_experience:
        jobs=jobs.filter(experience_required__gte=int(min_experience))
    if max_experience:
        jobs=jobs.filter(experience_required__lte=int(max_experience))
    if search_query:
        jobs = jobs.filter(Q(title__icontains=search_query) | Q(description__icontains=search_query)
                           | Q(company__name__icontains=search_query)| Q(location__icontains=search_query)|
                           Q(salary__icontains=search_query)| Q(category__name__icontains=search_query))   
      
    if company_name:
            jobs = jobs.filter(company__name=company_name)
    if location:
            jobs = jobs.filter(location__iexact=location)
    if salary:
            jobs = jobs.filter(salary__gte=salary)
    if request.user.is_authenticated and request.user.is_employer:
     jobs = jobs.filter(created_by=request.user)
    if min_salary:
        jobs=jobs.filter(salary__gte=int(min_salary))
    if max_salary:
        jobs=jobs.filter(salary__lte=int(max_salary))
    
    paginator = Paginator(jobs, 2)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
  
    return render(request, 'all_jobs.html', {'jobs': jobs,'companies': companies, 'locations': locations,
                                         'search_query': search_query, 'selected_company': company_name,
                                         'categories': categories,
                                         'page_obj': page_obj,'selected_category':category,
                                         'salary': salary,
                                         'selected_location': location,
                                            'min_experience':min_experience,
                                            'max_experience':max_experience,
                                            'min_salary':min_salary,
                                            'max_salary':max_salary
                                         })
@login_required
def view_job_applications(request, slug):
    job = Job.objects.get(slug=slug)
    applications = job.applications.all()
    gender=request.GET.get('gender','')
    status=request.GET.get('status','')
    min_age=request.GET.get('min_age','')
    max_age=request.GET.get('max_age','')
    if gender:
        applications=applications.filter(gender=gender)
    if status:
        applications=applications.filter(status=status)
    if min_age:
        applications=applications.filter(age__gte=int(min_age))
    if max_age:
        applications=applications.filter(age__lte=int(max_age))
    
    paginator = Paginator(applications, 2)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
  
    return render(request, 'job_applicants.html', {'applications': applications, 'job': job,
                                                'gender':gender,'status':status,'min_age':min_age,'max_age':max_age,
                                                'page_obj': page_obj})
@login_required
def applicant_details(request, id):
    application = Application.objects.get(id=id)
    if request.method == 'POST':
        status = request.POST.get('status')
        application = Application.objects.get(id=id)
        application.status = status
        messages.success(request, 'Application status updated successfully.')
        application.save()
        send_application_status_email(application, status)
  
    return render(request, 'applicant_details.html', {'applicant': application})
@login_required
def view_all_applications(request, user_id):
    categories= Category.objects.all()
    user = CustomUser.objects.get(id=user_id)
    applications = user.allapplications.all()
    status=request.GET.get('status','')
    category=request.GET.get('category','')
    if status:
     applications=applications.filter(status=status)
    if category:
     applications=applications.filter(job__category__name=category)
   
    return render(request, 'all_applications.html', {'applications': applications,
                  'status':status, 'selected_category': category, 'categories': categories})

@login_required
def add_category(request):
    if request.method == 'POST':
        form = Categoryform(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category added successfully.')
            return redirect('view_all_jobs')
        else:
            messages.error(request, 'An error has occurred. Please try again.')
    else:
        form = Categoryform()
    return render(request, 'add_category.html', {'form': form})

