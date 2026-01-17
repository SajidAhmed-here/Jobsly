from django.contrib import admin
from .models import CustomUser, Company, Job, Application,Category,Passwordresetcode
from django.contrib.auth.admin import UserAdmin

# Register your models here
class passwordresetcodeadmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'code', 'created_at')
    readonly_fields = ('created_at',)
class Categoryadmin(admin.ModelAdmin):
    list_display = ('id', 'name','slug')
    list_editable = ('name',)
    search_fields = ('name',)
    readonly_fields = ('slug',)
class allapplications(admin.TabularInline): 
    model = Application
    extra = 0
    fields = ('job', 'applicant', 'applied_at','status')
    readonly_fields = ('applied_at',)
class applicationadmin(admin.ModelAdmin):
    list_display = ('id', 'job', 'applicant', 'applied_at','status')
    readonly_fields = ('applied_at',)
    search_fields = ('job__title', 'applicant__username')
    list_filter = ('applied_at', 'job__company__name')
    list_editable = ('status',)
    
class alljobs(admin.TabularInline):
    model = Job
    extra = 0
    fields = ('title', 'location', 'posted_at','created_by')
    readonly_fields = ('posted_at',)

class companyadmin(admin.ModelAdmin):
    list_display = ('id', 'name','slug')
    list_editable = ('name',)
    search_fields = ('name',)
    readonly_fields = ('slug',)
    inlines = [alljobs]

class jobadmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'company', 'salary', 'location', 'posted_at', 'updated_at','slug')
    list_editable=( 'title','location','salary')
    readonly_fields = ('posted_at', 'updated_at', 'slug')
    search_fields = ('title', 'company__name', 'location')
    list_filter = ('posted_at', 'company__name', 'location', 'salary')
    inlines = [allapplications]
    fields=('company', 'title', 'slug', 'salary', 'description', 'created_by', 'location', 'posted_at', 'updated_at', 'category','experience_required')
class useradmin(UserAdmin):
    model = CustomUser

    list_display = ('id', 'username', 'email', 'is_employer', 'is_job_seeker', 'slug')
    list_editable = ('email',)
    search_fields = ('username', 'email')
    list_filter = ('is_employer', 'is_job_seeker')
    readonly_fields = ('slug',)

    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Permissions', {
            'fields': ('is_employer', 'is_job_seeker', 'is_staff', 'is_active', 'is_superuser')
        }),
        ('Personal info', {'fields': ('first_name', 'last_name')}),
        ('Other', {'fields': ('slug',)}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'is_employer', 'is_job_seeker', 'password1', 'password2'),
        }),
    )
from .models import CustomUser, Company, Job, Application
admin.site.register(CustomUser,useradmin)
admin.site.register(Company,companyadmin)
admin.site.register(Job,jobadmin)
admin.site.register(Application,applicationadmin)
admin.site.register(Category,Categoryadmin)
admin.site.register(Passwordresetcode,passwordresetcodeadmin)