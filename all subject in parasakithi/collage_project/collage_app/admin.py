from django.contrib import admin
from .models import Attendance
from .models import Activity
from .models import NMEPaper
from .models import PersonalDetails

# Register your models here.


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('name', 'date_of_birth', 'programme', 'attended_days')  # Update this line



@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'dob', 'programme', 'event_name', 'result')
    search_fields = ('first_name', 'dob')


# Register the NMEPaper model so it shows up in the Django admin interface
admin.site.register(NMEPaper)

# from django.contrib import admin
# from .models import Student

# class StudentAdmin(admin.ModelAdmin):
#     list_display = ('student_id', 'name', 'dob')  # Columns to display in the list view
#     search_fields = ('student_id', 'name')  # Fields to search in the admin panel

# admin.site.register(Student, StudentAdmin)



from .models import Student, Result

admin.site.register(Student)
admin.site.register(Result)