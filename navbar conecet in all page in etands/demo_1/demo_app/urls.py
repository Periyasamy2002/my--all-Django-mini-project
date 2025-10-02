
from django.contrib import admin
from django.urls import path
from . import views
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home',views.home),
    path('',TemplateView.as_view(template_name='home.html'),name='home.html'),
    path('saran',views.saran,name='saran')
]
