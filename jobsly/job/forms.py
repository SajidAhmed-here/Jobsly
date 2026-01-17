from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser,Application,Company,Job,Category
from django import forms
from  django.contrib.auth.forms import UserChangeForm
class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'is_employer', 'is_job_seeker')
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password'].widget = forms.HiddenInput()
class Categoryform(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
    
class jobform(forms.ModelForm):
    class Meta:
        model = Job
        fields = [ 'category', 'company', 'title', 'description', 'location', 'salary','experience_required']
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super(jobform, self).__init__(*args, **kwargs)
        if user:
          self.fields['company'].queryset = Company.objects.filter(employer=user)
        
class Companyform(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['name', 'description']
class CustomUserCreationForm(UserCreationForm):
    email=forms.EmailField(required=True)
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'is_employer', 'is_job_seeker','password1', 'password2')
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists")
        return email
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if CustomUser.objects.filter(username=username).exists():
            raise forms.ValidationError("Username already exists")
        return username
class Applicationform(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['name', 'email', 'address', 'age', 'gender', 'phone_number', 'resume']
    