from django.shortcuts import render
from . models import ProjectsSiva
from django.http import JsonResponse

# Create your views here.
def index(request):
    return render(request,"index.html")
def signup(request):
    return render(request,"signup.html")

def signin(request):
    return render(request,"signin.html")

def delete(request):
    return render(request,"delete.html")
def update(request):
    return render(request,"update.html")

def homepage(request):
    return render(request,"homepage.html")

def create_user(request): # in request have fd data
    try:
            Emarket_user_record = ProjectsSiva()
            un = request.POST.get('username', 'dummyusername')
            pwd = request.POST.get('password', 'dummypassword')
            em = request.POST.get('email', 'dummyemail')
            # Smarket_user_record = ProjectsSiva.objects.create
            # (
            # username=un,
            # password=pwd,
            # email=em
            # )
            Emarket_user_record.username=un
            Emarket_user_record.password=pwd
            Emarket_user_record.email=em
            Emarket_user_record.save()
            data = {"status_code":"your account created successfully with the name:"+un }
            payload = {
                'usersignupresponse': data
            }
    except:
       
        data = {"status_code":"error in account creation"}
        payload = {
            'usersignupresponse': data
        }
    return JsonResponse(payload)

def signin_user(request): # in request have fd data
    text_message = "empty"
    try:
            
            Smarket_user_record = ProjectsSiva()
           
            un_em = request.POST.get('username_or_email', 'dummyusername_dummyemail')
            
            pwd = request.POST.get('password', 'dummypassword')
            
          
         
            if ProjectsSiva.objects.filter(username=un_em).count()>0 :
                
                Smarket_user_record= ProjectsSiva.objects.get(username=un_em)
                
                text_message= Smarket_user_record.password
               
                if Smarket_user_record.password==pwd:
                    
                     
                    data = {"status_code":"1","status_message":"signin success"}
                    
                    payload = {
                    'usersignupresponse': data
                 }
                    return JsonResponse(payload)
                else:
                    
                    data = {"status_code":"0","status_message":"signin failed"}
                    payload = {
                    'usersignupresponse': data
                    }
                    return JsonResponse(payload)
            else:
                
                data = {"status_code":"0","status_message":"username wrong and not available"}
                payload = {
                'usersignupresponse': data
                }
                return JsonResponse(payload)
                         
    
    except:
       
        data = {"status_code":"error in account creation", "text_message":text_message+","+un_em  }
        payload = {
            'usersignupresponse': data
        }
    return JsonResponse(payload)

def update_user(request): # in request have fd data
    currentLineNumber=0
    text_message = "empty"
    try:
            currentLineNumber = 1
            Smarket_user_record = ProjectsSiva()
            currentLineNumber = 2
            un_em = request.POST.get('username_or_email', 'dummyusername_dummyemail')
            currentLineNumber = 3
            pwd = request.POST.get('password', 'dummypassword')
            currentLineNumber = 4
          
         
            if ProjectsSiva.objects.filter(username=un_em).count()>0 :
                currentLineNumber = 5
                Smarket_user_record= ProjectsSiva.objects.get(username=un_em)
                currentLineNumber = 6
                Smarket_user_record.password=pwd
                Smarket_user_record.save()
                
                data = {"status_code":"1","status_message":"record updated success"}
                payload = {
                'usersignupresponse': data
                }
                return JsonResponse(payload)
            else:
                currentLineNumber = 10
                data = {"status_code":"0","status_message":"username "+un_em+" is wrong and not available , cannot update"}
                payload = {
                'usersignupresponse': data
                }
                return JsonResponse(payload)
                         
    
    except:
       
        data = {"status_code":"error in account creation","currentLineNumber":currentLineNumber, "text_message":text_message+","+un_em  }
        payload = {
            'usersignupresponse': data
        }
    return JsonResponse(payload)

def delete_user(request): # in request have fd data
    currentLineNumber=0
    text_message = "empty"
    try:
            currentLineNumber = 1
            Smarket_user_record = ProjectsSiva()
            currentLineNumber = 2
            un_em = request.POST.get('username_or_email', 'dummyusername_dummyemail')
            currentLineNumber = 3
            
            currentLineNumber = 4
          
         
            if ProjectsSiva.objects.filter(username=un_em).count()>0 :
                currentLineNumber = 5
                Smarket_user_record= ProjectsSiva.objects.get(username=un_em)
                currentLineNumber = 6
                Smarket_user_record.delete()
                
                data = {"status_code":"1","status_message":"record deleted success"}
                payload = {
                'usersignupresponse': data
                }
                return JsonResponse(payload)
            else:
                currentLineNumber = 10
                data = {"status_code":"0","status_message":"username "+un_em+" is wrong and not available , cannot delete"}
                payload = {
                'usersignupresponse': data
                }
                return JsonResponse(payload)
                         
    
    except:
       
        data = {"status_code":"error in account creation","currentLineNumber":currentLineNumber, "text_message":text_message+","+un_em  }
        payload = {
            'usersignupresponse': data
        }
    return JsonResponse(payload)

