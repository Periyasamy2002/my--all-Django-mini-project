from django.views.generic import TemplateView
from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
    path('add-admin/', views.add_admin, name='add_admin'),
    path('',TemplateView.as_view(template_name='navbar_2.html'),name='navbar2'),
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/update/<int:attendance_id>/', views.update_attendance, name='update_attendance'),
    path('attendance/delete/<int:attendance_id>/', views.delete_attendance, name='delete_attendance'),
    path('result/', views.attendance_result, name='attendance_result'),
    path('extra_result/', views.extra_result, name='extra_result'),
    path('input/', views.input_form, name='input_form'),
    path('update/<int:pk>/', views.update_activity, name='update_activity'),
    path('delete/<int:pk>/', views.delete_activity, name='delete_activity'),
    path('nme/result/', views.nme_result, name='nme_result'),
    path('nme_input/', views.nme_input, name='nme_input'),
    path('update_nme/<int:paper_id>/', views.update_nme, name='update_nme'),  # Update URL
    path('delete_nme/<int:paper_id>/', views.delete_nme, name='delete_nme'),
    path('personal_form', views.personal_form, name='personal_form'),  # Form and display records
    path('update-Personal/<int:record_id>/', views.update_record, name='update_record'),  # Update functionality
    path('delete/<int:record_id>/', views.delete_record, name='delete_record'),
    path('personal_details/', views.validate_and_show_details, name='personal_details'),
    

    path('save_marks/', views.save_marks, name='save_marks'),
     path("update-marks/<str:student_id>/", views.update_marks, name="update_marks"),
    path("delete-students/<str:students_id>/", views.delete_student, name="delete_student"),
     path('check-result/', views.check_result, name='check_result'),
      path("check-arrear/", views.check_arrear, name="check_arrear"),  # For checking arrears only

]
