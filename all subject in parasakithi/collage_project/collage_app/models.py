from django.db import models

# Create your models here.
class Attendance(models.Model):
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    programme = models.CharField(max_length=100)
    attended_days = models.IntegerField()
    total_days = models.IntegerField(default=90)  # Assuming 90 days in total
    is_eligible_for_exam = models.BooleanField()

    @property
    def is_eligible_for_exam(self):
        return self.percentage >= 60

    @property
    def percentage(self):
        return (self.attended_days / self.total_days) * 100
    
    @property
    def formatted_percentage(self):
        return f"{self.percentage:4.1f}" 

    def __str__(self):
        return f"{self.name} - {self.programme}"

from django.db import models


class Activity(models.Model):
    # Choices for result
    RESULT_CHOICES = [
        ('winner', 'Winner'),
        ('runner_up', 'Runner-up'),
        ('participant', 'Participant'),
    ]

    first_name = models.CharField(max_length=100)
    dob = models.DateField()
    programme = models.CharField(max_length=100)
    event_name = models.CharField(max_length=100)
    certificate_image = models.ImageField(upload_to='certificates/', blank=True, null=True)
    result = models.CharField(max_length=100, choices=RESULT_CHOICES, default='participant')

    class Meta:
        verbose_name = 'Extracurricular Activity'
        verbose_name_plural = 'Extracurricular Activities'

    def __str__(self):
        return f'{self.first_name} - {self.event_name}'

# models.py

from django.db import models

class NMEPaper(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20)
    dob = models.DateField()
    paper_name = models.CharField(max_length=100)
    nme_details = models.TextField()  # You can use this for additional details if needed.

    def __str__(self):
        return self.name


# Student Model


from django.db import models

class PersonalDetails(models.Model):
    roll_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    programme = models.CharField(max_length=100)
    dob = models.DateField()
    gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')])
    blood_group = models.CharField(max_length=3)
    phone_number = models.CharField(max_length=15)
    address = models.TextField()
    mother_name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    email_id = models.EmailField(unique=True)
    profile_image = models.ImageField(upload_to='profile_images/')

    def __str__(self):
        return f"{self.name} ({self.roll_number})"




from django.db import models
import datetime

class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    dob = models.DateField(default=datetime.date(2000, 1, 1))

    def __str__(self):
        return f"{self.name} ({self.student_id})"

class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    # First Set of Subjects
    general_tamil_paper_1 = models.IntegerField(blank=True, null=True)
    general_english_paper_1 = models.IntegerField(blank=True, null=True)
    digital_principles_and_computer_organization = models.IntegerField(blank=True, null=True)
    programming_in_c = models.IntegerField(blank=True, null=True)
    c_programming_lab = models.IntegerField(blank=True, null=True)
    algebra_and_differential_equations = models.IntegerField(blank=True, null=True)
    environmental_studies = models.IntegerField(blank=True, null=True)

    # Second Set of Subjects
    general_tamil_paper_2 = models.IntegerField(blank=True, null=True)
    general_english_paper_2 = models.IntegerField(blank=True, null=True)
    microprocessors = models.IntegerField(blank=True, null=True)
    object_oriented_programming_with_cpp = models.IntegerField(blank=True, null=True)
    object_oriented_programming_using_cpp_lab = models.IntegerField(blank=True, null=True)
    discrete_mathematics = models.IntegerField(blank=True, null=True)
    value_education = models.IntegerField(blank=True, null=True)

    # Third Set of Subjects
    general_tamil_paper_3 = models.IntegerField(blank=True, null=True)
    general_english_paper_3 = models.IntegerField(blank=True, null=True)
    programming_in_java = models.IntegerField(blank=True, null=True)
    system_programming_and_operating_system = models.IntegerField(blank=True, null=True)
    java_programming_lab = models.IntegerField(blank=True, null=True)
    probability_and_statistics = models.IntegerField(blank=True, null=True)
    numerical_skills = models.IntegerField(blank=True, null=True)
    yoga = models.IntegerField(blank=True, null=True)

    # Fourth Set of Subjects
    general_tamil_paper_4 = models.IntegerField(blank=True, null=True)
    general_english_paper_4 = models.IntegerField(blank=True, null=True)
    web_programming = models.IntegerField(blank=True, null=True)
    web_programming_lab = models.IntegerField(blank=True, null=True)
    data_structures = models.IntegerField(blank=True, null=True)
    operations_research = models.IntegerField(blank=True, null=True)
    quantitative_aptitude = models.IntegerField(blank=True, null=True)
    nss = models.IntegerField(blank=True, null=True)
    computer_for_digital_era = models.IntegerField(blank=True, null=True)
    office_automation = models.IntegerField(blank=True, null=True)

    # Fifth Set of Subjects (Newly Added)
    relational_database_management_system = models.IntegerField(blank=True, null=True)
    computer_network = models.IntegerField(blank=True, null=True)
    web_programming_with_php = models.IntegerField(blank=True, null=True)
    multimedia_and_its_application = models.IntegerField(blank=True, null=True)
    desktop_publishing_using_photoshop = models.IntegerField(blank=True, null=True)

    def get_status(self):
        subjects = [
            self.general_tamil_paper_1, self.general_english_paper_1,
            self.digital_principles_and_computer_organization, self.programming_in_c,
            self.c_programming_lab, self.algebra_and_differential_equations, self.environmental_studies,
            self.general_tamil_paper_2, self.general_english_paper_2,
            self.microprocessors, self.object_oriented_programming_with_cpp,
            self.object_oriented_programming_using_cpp_lab, self.discrete_mathematics,
            self.value_education, self.general_tamil_paper_3,
            self.general_english_paper_3, self.programming_in_java,
            self.system_programming_and_operating_system, self.java_programming_lab,
            self.probability_and_statistics, self.numerical_skills, self.yoga,
            self.general_tamil_paper_4, self.general_english_paper_4,
            self.web_programming, self.web_programming_lab, self.data_structures,
            self.operations_research, self.quantitative_aptitude,
            self.nss, self.computer_for_digital_era, self.office_automation,
            self.relational_database_management_system, self.computer_network,
            self.web_programming_with_php, self.multimedia_and_its_application,
            self.desktop_publishing_using_photoshop
        ]
        return "Fail" if any(m is not None and m < 35 for m in subjects) else "Pass"

    def __str__(self):
        return f"{self.student.name} - {self.get_status()}"
