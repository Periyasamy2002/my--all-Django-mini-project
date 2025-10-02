
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.index,name='index'),
    path("signup",views.signup,name="signup"),
    path("signin",views.signin,name="signin"),
    path("update",views.update,name="update"),
    path("delete",views.delete,name="delete"),
    path("homepage",views.homepage,name="homepage"),

    path('create_user', views.create_user,name='create-user'),# to point out the create_user method
    path('signin_user', views.signin_user,name='signin-user'),# to point out the create_user method
    path('update_user', views.update_user,name='update-user'),# to point out the create_user method
    path('delete_user', views.delete_user,name='delete-user'),# to point out the create_user method
]
