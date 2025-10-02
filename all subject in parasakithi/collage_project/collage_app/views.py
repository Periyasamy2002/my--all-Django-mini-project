from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Attendance
from django.core.serializers import serialize
from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect, get_object_or_404
from .models import Activity



def admin_login(request):
    if request.user.is_authenticated:
        return redirect('admin_panel')  # Redirect to panel if already logged in

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None and user.is_staff:  # Ensure user is an admin
            login(request, user)
            return redirect('admin_panel')
        else:
            return render(request, 'admin_login.html', {"error": "Invalid credentials or not an admin user."})

    return render(request, 'admin_login.html')

@login_required
def admin_panel(request):
    return render(request, 'admin_panel.html')

def admin_logout(request):
    logout(request)
    return redirect('admin_login')  # Redirect to login page after logout

@login_required
def add_admin(request):
    if not request.user.is_superuser:  # Only superusers can create admins
        return redirect('admin_panel')

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')

        if User.objects.filter(username=username).exists():
            return render(request, 'add_admin.html', {'error': 'User already exists'})

        user = User.objects.create_user(username=username, email=email, password=password)
        user.is_staff = True  # Make the user an admin
        user.save()

        return redirect('admin_panel')

    return render(request, 'add_admin.html')

from django.shortcuts import render, redirect


# Attendance form view
def attendance_list(request):
    # Fetch all attendance records from the database
    attendance_list = Attendance.objects.all()

    # Handle form submission if POST request is made
    if request.method == 'POST':
        # Collect form data
        name = request.POST.get('name')
        date_of_birth = request.POST.get('date_of_birth')
        programme = request.POST.get('programme')
        attended_days = request.POST.get('attended_days')

        # Create and save the new attendance record
        attendance = Attendance(
            name=name,
            date_of_birth=date_of_birth,
            programme=programme,
            attended_days=attended_days,
        )
        attendance.save()  # Save to the database
        return redirect('attendance_list')  # Redirect to reload the page

    return render(request, 'attendance_form.html', {'attendance_list': attendance_list})

# Optionally, add the update and delete functionality here if needed


def update_attendance(request, attendance_id):
    attendance = get_object_or_404(Attendance, id=attendance_id)

    if request.method == 'POST':
        attendance.name = request.POST.get('name')
        attendance.date_of_birth = request.POST.get('date_of_birth')
        attendance.programme = request.POST.get('programme')
        attendance.attended_days = request.POST.get('attended_days')
        attendance.save()
        return redirect('attendance_list')

    return render(request, 'update_attendance.html', {'attendance': attendance})



def delete_attendance(request, attendance_id):
    attendance = get_object_or_404(Attendance, id=attendance_id)
    
    if request.method == 'POST':
        attendance.delete()
        return redirect('attendance_list')

    return render(request, 'confirm_delete.html', {'attendance': attendance})


 # Ensure you import your model

def attendance_result(request):
    attendance_list = None
    labels = []
    attended_days = []
    error_message = None  # For handling errors like no records found

    if request.method == 'POST':
        name = request.POST.get('name')
        dob = request.POST.get('dob')

        # Check for missing fields and display an error message
        if not name or not dob:
            error_message = "Please provide both name and date of birth."
        else:
            # Query the Attendance model based on name and date of birth
            attendance_list = Attendance.objects.filter(name=name, date_of_birth=dob)

            # If no attendance records were found, show a message
            if not attendance_list:
                error_message = "No attendance records found for the provided details."
            else:
                # Prepare the data for the chart
                labels = [attendance.date_of_birth.strftime('%Y-%m-%d') for attendance in attendance_list]
                attended_days = [attendance.attended_days for attendance in attendance_list]

    # Return the response with data for rendering
    return render(request, 'attendance_result.html', {
        'attendance_list': attendance_list,
        'attendance_labels': labels,
        'attendance_attended_days': attended_days,
        'error_message': error_message
    })


from django.shortcuts import render, redirect, get_object_or_404
from .models import Activity

# View to display the form and handle POST requests
def input_form(request):
    if request.method == 'POST':
        # Retrieve data from the POST request
        first_name = request.POST.get('first_name')
        dob = request.POST.get('dob')
        programme = request.POST.get('programme')
        event_name = request.POST.get('event_name')
        certificate_image = request.FILES.get('certificate_image')
        result = request.POST.get('result')

        # Validate the data (basic validation)
        if first_name and dob and programme and event_name and certificate_image and result:
            # Create a new Activity entry and save it to the database
            activity = Activity(
                first_name=first_name,
                dob=dob,
                programme=programme,
                event_name=event_name,
                certificate_image=certificate_image,
                result=result
            )
            activity.save()
            return redirect('input_form')  # Redirect to the same page after saving the activity
        else:
            # If form data is missing, show an error message (optional)
            return render(request, 'input_form.html', {'error': 'All fields are required!'})

    activities = Activity.objects.all()  # Retrieve all activities from the database
    return render(request, 'input_form.html', {'activities': activities})

# View to update an activity
def update_activity(request, pk):
    activity = get_object_or_404(Activity, pk=pk)

    if request.method == 'POST':
        # Retrieve and update the activity's data
        activity.first_name = request.POST.get('first_name')
        activity.dob = request.POST.get('dob')
        activity.programme = request.POST.get('programme')
        activity.event_name = request.POST.get('event_name')
        activity.result = request.POST.get('result')

        # If a new certificate image is uploaded, update it
        certificate_image = request.FILES.get('certificate_image')
        if certificate_image:
            activity.certificate_image = certificate_image

        activity.save()
        return redirect('input_form')  # Redirect back to the input form page

    return render(request, 'update_activity.html', {'activity': activity})

# View to delete an activity
def delete_activity(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    activity.delete()
    return redirect('input_form')  # Redirect to the input form page after deletion


def extra_result (request):
    activity = None
    if request.method == 'GET':
        first_name = request.GET.get('first_name')
        dob = request.GET.get('dob')
        
        # Query the database to find an activity matching first name and date of birth
        try:
            activity = Activity.objects.get(first_name=first_name, dob=dob)
        except Activity.DoesNotExist:
            activity = None  # No matching activity found

    return render(request, 'extra_result.html', {'activity': activity})


from django.shortcuts import render, redirect
from .models import NMEPaper

from django.shortcuts import render, redirect, get_object_or_404
from .models import NMEPaper
from django.http import Http404

def nme_input(request):
    success_message = None
    error_message = None

    if request.method == 'POST':
        # Get data from the form
        name = request.POST.get('name')
        dob = request.POST.get('dob')
        roll_no = request.POST.get('roll_no')
        paper_name = request.POST.get('paper_name')

        try:
            # Save the data to the database
            NMEPaper.objects.create(
                name=name,
                dob=dob,
                roll_no=roll_no,
                paper_name=paper_name,
                nme_details="Default NME details"
            )
            success_message = "Data saved successfully!"
        except Exception as e:
            error_message = f"Error saving data: {str(e)}"

    # Fetch all NME papers to display in the table
    papers = NMEPaper.objects.all()

    return render(request, 'nme_input.html', {
        'success_message': success_message,
        'error_message': error_message,
        'papers': papers
    })

# Update View
def update_nme(request, paper_id):
    paper = get_object_or_404(NMEPaper, id=paper_id)  # Fetch the paper by ID
    success_message = None
    error_message = None

    if request.method == 'POST':
        # Get the updated data from the form
        paper.name = request.POST.get('name')
        paper.dob = request.POST.get('dob')
        paper.roll_no = request.POST.get('roll_no')
        paper.paper_name = request.POST.get('paper_name')

        try:
            paper.save()  # Save the updated paper
            success_message = "Data updated successfully!"
            return redirect('nme_input')  # Redirect back to the main page after update
        except Exception as e:
            error_message = f"Error updating data: {str(e)}"

    return render(request, 'update_nme.html', {
        'paper': paper,
        'success_message': success_message,
        'error_message': error_message
    })


from django.shortcuts import render, redirect, get_object_or_404
from .models import NMEPaper

# Delete View
def delete_nme(request, paper_id):
    paper = get_object_or_404(NMEPaper, id=paper_id)  # Fetch the paper by ID

    try:
        paper.delete()  # Delete the paper
        return redirect('nme_input')  # Redirect back to the list page after deletion
    except Exception as e:
        return render(request, 'nme_input.html', {
            'error_message': f"Error deleting data: {str(e)}"
        })

def nme_result(request):
    # Handle form submission on nme_result page
    if request.method == 'POST':
        name = request.POST.get('name')
        dob = request.POST.get('dob')

        try:
            # Try to find the matching NME paper based on name and dob
            nme_details = NMEPaper.objects.get(name=name, dob=dob)
            return render(request, 'nme_result.html', {'nme_details': nme_details})
        except NMEPaper.DoesNotExist:
            error_message = 'No matching NME paper details found.'
            return render(request, 'nme_result.html', {'error_message': error_message})

    # In case of no POST request, show just the form
    return render(request, 'nme_result.html')



from django.shortcuts import render, redirect
from django.contrib import messages  # For alerts
from .models import Student, Result

# Save Student Marks
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student, Result


from .models import PersonalDetails
from django.db import IntegrityError

# The view to handle displaying and submitting the form
def personal_form(request):
    if request.method == 'POST':
        # Get data from the POST request
        roll_number = request.POST.get('roll_number')
        name = request.POST.get('name')
        programme = request.POST.get('programme')
        dob = request.POST.get('dob')
        gender = request.POST.get('gender')
        blood_group = request.POST.get('blood_group')
        phone_number = request.POST.get('phone_number')
        address = request.POST.get('address')
        mother_name = request.POST.get('mother_name')
        father_name = request.POST.get('father_name')
        email_id = request.POST.get('email_id')
        profile_image = request.FILES.get('profile_image')

        # Save the data to the database
        PersonalDetails.objects.create(
            roll_number=roll_number,
            name=name,
            programme=programme,
            dob=dob,
            gender=gender,
            blood_group=blood_group,
            phone_number=phone_number,
            address=address,
            mother_name=mother_name,
            father_name=father_name,
            email_id=email_id,
            profile_image=profile_image
        )
        return redirect('personal_form')

    # Fetch all records from the database
    records = PersonalDetails.objects.all()

    # Pass the records to the template for display
    return render(request, 'personal_form.html', {'records': records})


# Update record view
def update_record(request, record_id):
    record = get_object_or_404(PersonalDetails, id=record_id)

    if request.method == 'POST':
        # Update the record with the form data
        record.roll_number = request.POST.get('roll_number')
        record.name = request.POST.get('name')
        record.programme = request.POST.get('programme')
        record.dob = request.POST.get('dob')
        record.gender = request.POST.get('gender')
        record.blood_group = request.POST.get('blood_group')
        record.phone_number = request.POST.get('phone_number')
        record.address = request.POST.get('address')
        record.mother_name = request.POST.get('mother_name')
        record.father_name = request.POST.get('father_name')
        record.email_id = request.POST.get('email_id')
        
        if request.FILES.get('profile_image'):
            record.profile_image = request.FILES.get('profile_image')

        # Save the updated record
        record.save()
        return redirect('personal_form')

    return render(request, 'update_form.html', {'record': record})


# Delete record view (directly deletes the record)
def delete_record(request, record_id):
    record = get_object_or_404(PersonalDetails, id=record_id)
    
    # Delete the record immediately
    record.delete()
    
    # Redirect back to the form page
    return redirect('personal_form')



def validate_and_show_details(request):
    error = None
    details = None

    if request.method == 'POST':
        roll_number = request.POST.get('roll_number')
        dob = request.POST.get('dob')

        try:
            # Fetch user details from the database
            details = PersonalDetails.objects.get(roll_number=roll_number, dob=dob)
        except PersonalDetails.DoesNotExist:
            # If no match is found, show error
            error = "Invalid Roll Number or Date of Birth!"
        
        # If details are found, redirect to personal_data.html and pass the details
        if details:
            return render(request, 'personal_data.html', {'details': details})

    # If form is not submitted or details not found, stay on the same page
    return render(request, 'personal_details.html', {'error': error})




from django.shortcuts import render
from .models import Student, Result

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


from django.shortcuts import render, redirect
from .models import Student, Result
from django.http import HttpResponse

def save_marks(request):
    if request.method == "POST":
        name = request.POST.get("name")
        roll_number = request.POST.get("roll_number")
        dob = request.POST.get("dob")

        # Get or create the student
        student, created = Student.objects.get_or_create(
            student_id=roll_number,
            defaults={'name': name, 'dob': dob}
        )

        # Save marks
        result = Result.objects.create(
            student=student,
            general_tamil_paper_1=request.POST.get("general_tamil_paper_1") or None,
            general_english_paper_1=request.POST.get("general_english_paper_1") or None,
            digital_principles_and_computer_organization=request.POST.get("digital_principles_and_computer_organization") or None,
            programming_in_c=request.POST.get("programming_in_c") or None,
            c_programming_lab=request.POST.get("c_programming_lab") or None,
            algebra_and_differential_equations=request.POST.get("algebra_and_differential_equations") or None,
            environmental_studies=request.POST.get("environmental_studies") or None,

            general_tamil_paper_2=request.POST.get("general_tamil_paper_2") or None,
            general_english_paper_2=request.POST.get("general_english_paper_2") or None,
            microprocessors=request.POST.get("microprocessors") or None,
            object_oriented_programming_with_cpp=request.POST.get("object_oriented_programming_cpp") or None,
            object_oriented_programming_using_cpp_lab=request.POST.get("object_oriented_programming_cpp_lab") or None,
            discrete_mathematics=request.POST.get("discrete_mathematics") or None,
            value_education=request.POST.get("value_education") or None,

            general_tamil_paper_3=request.POST.get("general_tamil_paper_3") or None,
            general_english_paper_3=request.POST.get("general_english_paper_3") or None,
            programming_in_java=request.POST.get("programming_in_java") or None,
            system_programming_and_operating_system=request.POST.get("system_programming_and_operating_system") or None,
            java_programming_lab=request.POST.get("java_programming_lab") or None,
            probability_and_statistics=request.POST.get("probability_and_statistics") or None,
            numerical_skills=request.POST.get("numerical_skills") or None,
            yoga=request.POST.get("yoga") or None,

            general_tamil_paper_4=request.POST.get("general_tamil_paper_4") or None,
            general_english_paper_4=request.POST.get("general_english_paper_4") or None,
            web_programming=request.POST.get("web_programming") or None,
            web_programming_lab=request.POST.get("web_programming_lab") or None,
            data_structures=request.POST.get("data_structures") or None,
            operations_research=request.POST.get("operations_research") or None,
            quantitative_aptitude=request.POST.get("quantitative_aptitude") or None,
            nss=request.POST.get("nss") or None,
            computer_for_digital_era=request.POST.get("computer_for_digital_era") or None,
            office_automation=request.POST.get("office_automation") or None,

            relational_database_management_system=request.POST.get("relational_database_management_system") or None,
            computer_network=request.POST.get("computer_network") or None,
            web_programming_with_php=request.POST.get("web_programming_with_php") or None,
            multimedia_and_its_application=request.POST.get("multimedia_and_its_application") or None,
            desktop_publishing_using_photoshop=request.POST.get("desktop_publishing_using_photoshop") or None,
        )

        return HttpResponse("Marks saved successfully!")

    return render(request, "student_marks.html")
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Student, Result

def save_marks(request):
    if request.method == "POST":
        name = request.POST.get("name")
        roll_number = request.POST.get("roll_number")
        dob = request.POST.get("dob")

        # Get or create the student
        student, created = Student.objects.get_or_create(
            student_id=roll_number,
            defaults={'name': name, 'dob': dob}
        )

        # Get or create the result entry for the student
        result, created = Result.objects.get_or_create(student=student)

        # Update marks dynamically based on form input
        for field in Result._meta.fields:
            if field.name not in ["id", "student"]:
                value = request.POST.get(field.name)
                setattr(result, field.name, int(value) if value else None)

        result.save()

        return redirect("save_marks")  # Redirect to refresh the page after submission

    # Fetch all students along with their marks
    students = Student.objects.all()
    
    return render(request, "student_marks.html", {"students": students})

from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Result

def save_marks(request):
    if request.method == "POST":
        name = request.POST.get("name")
        roll_number = request.POST.get("roll_number")
        dob = request.POST.get("dob")

        # Get or create the student
        student, created = Student.objects.get_or_create(
            student_id=roll_number,
            defaults={'name': name, 'dob': dob}
        )

        # Get or create the result entry for the student
        result, created = Result.objects.get_or_create(student=student)

        # Update marks dynamically based on form input
        for field in Result._meta.fields:
            if field.name not in ["id", "student"]:
                value = request.POST.get(field.name)
                setattr(result, field.name, int(value) if value else None)

        result.save()

        return redirect("save_marks")  # Redirect to refresh the page

    # Fetch all students with their marks
    students = Student.objects.all()
    
    return render(request, "student_marks.html", {"students": students})


from django.shortcuts import render, get_object_or_404, redirect
from .models import Student, Result

def update_marks(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)
    result = get_object_or_404(Result, student=student)

    # Prepare field names and corresponding values for display
    fields = [
        {"name": field.name, "label": field.name.replace("_", " ").title(), "value": getattr(result, field.name, "")}
        for field in Result._meta.fields if field.name not in ["id", "student"]
    ]

    if request.method == "POST":
        # Update student details
        student.name = request.POST.get("name")
        student.dob = request.POST.get("dob")
        student.save()

        # Update result marks
        for field in fields:
            value = request.POST.get(field["name"])
            setattr(result, field["name"], int(value) if value else None)

        result.save()

        return redirect("save_marks")  # Redirect after update

    return render(request, "update_marks.html", {"student": student, "result": result, "fields": fields})



def delete_student(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)
    student.delete()
    return redirect("save_marks")




from django.shortcuts import render, get_object_or_404
from .models import Student, Result  

def check_result(request):
    result = None
    subjects = None
    error = None
    status = "Pass"  # Default status is Pass

    if request.method == "POST":
        roll_number = request.POST.get("roll_number")
        dob = request.POST.get("dob")
        semester = request.POST.get("semester")  

        try:
            # Fetch student based on Roll Number and DOB
            student = get_object_or_404(Student, student_id=roll_number, dob=dob)
            result = get_object_or_404(Result, student=student)

            # Define semester-wise subjects
            semester_subjects = {
                "1": [
                    "general_tamil_paper_1", "general_english_paper_1",
                    "digital_principles_and_computer_organization", "programming_in_c",
                    "c_programming_lab", "algebra_and_differential_equations", "environmental_studies"
                ],
                "2": [
                    "general_tamil_paper_2", "general_english_paper_2",
                    "microprocessors", "object_oriented_programming_with_cpp",
                    "object_oriented_programming_using_cpp_lab", "discrete_mathematics",
                    "value_education"
                ],
                "3": [
                    "general_tamil_paper_3", "general_english_paper_3",
                    "programming_in_java", "system_programming_and_operating_system",
                    "java_programming_lab", "probability_and_statistics", "numerical_skills", "yoga"
                ],
                "4": [
                    "general_tamil_paper_4", "general_english_paper_4",
                    "web_programming", "web_programming_lab", "data_structures",
                    "operations_research", "quantitative_aptitude",
                    "nss", "computer_for_digital_era", "office_automation"
                ],
                "5": [
                    "relational_database_management_system", "computer_network",
                    "web_programming_with_php", "multimedia_and_its_application",
                    "desktop_publishing_using_photoshop"
                ]
            }

            # Get marks for selected semester subjects
            if semester in semester_subjects:
                subjects = {
                    field.replace("_", " ").title(): getattr(result, field, "N/A")
                    for field in semester_subjects[semester]
                }

                # Check if any subject has marks below 40
                for marks in subjects.values():
                    if isinstance(marks, int) and marks < 40:
                        status = "Fail"
                        break  # No need to check further

            else:
                error = "Invalid semester selection."

        except Student.DoesNotExist:
            error = "Student not found. Please check the Roll Number and Date of Birth."
        except Result.DoesNotExist:
            error = "Result not available for this student."

    return render(request, "result_sem.html", {"result": result, "subjects": subjects, "status": status, "error": error})

from django.shortcuts import render, get_object_or_404
from .models import Student, Result
from django.db import models

def check_arrear(request):
    result = None
    arrear_subjects = None
    error = None

    if request.method == "POST":
        roll_number = request.POST.get("roll_number")
        dob = request.POST.get("dob")
        semester = request.POST.get("semester")  # Get semester input

        try:
            # Fetch student based on Roll Number and DOB
            student = get_object_or_404(Student, student_id=roll_number, dob=dob)
            result = get_object_or_404(Result, student=student)

            # Define semester-wise subjects
            semester_subjects = {
                "1": [
                    "general_tamil_paper_1", "general_english_paper_1",
                    "digital_principles_and_computer_organization", "programming_in_c",
                    "c_programming_lab", "algebra_and_differential_equations", "environmental_studies"
                ],
                "2": [
                    "general_tamil_paper_2", "general_english_paper_2",
                    "microprocessors", "object_oriented_programming_with_cpp",
                    "object_oriented_programming_using_cpp_lab", "discrete_mathematics",
                    "value_education"
                ],
                "3": [
                    "general_tamil_paper_3", "general_english_paper_3",
                    "programming_in_java", "system_programming_and_operating_system",
                    "java_programming_lab", "probability_and_statistics", "numerical_skills", "yoga"
                ],
                "4": [
                    "general_tamil_paper_4", "general_english_paper_4",
                    "web_programming", "web_programming_lab", "data_structures",
                    "operations_research", "quantitative_aptitude",
                    "nss", "computer_for_digital_era", "office_automation"
                ],
                "5": [
                    "relational_database_management_system", "computer_network",
                    "web_programming_with_php", "multimedia_and_its_application",
                    "desktop_publishing_using_photoshop"
                ]
            }

            # Get arrear subjects (marks < 40)
            if semester in semester_subjects:
                arrear_subjects = {
                    field.replace("_", " ").title(): getattr(result, field, "N/A")
                    for field in semester_subjects[semester]
                    if getattr(result, field, None) is not None and getattr(result, field) < 40
                }
            else:
                error = "Invalid semester selection."

        except Student.DoesNotExist:
            error = "Student not found. Please check the Roll Number and Date of Birth."
        except Result.DoesNotExist:
            error = "Result not available for this student."

    return render(request, "arrear_sem.html", {"result": result, "arrear_subjects": arrear_subjects, "error": error})


