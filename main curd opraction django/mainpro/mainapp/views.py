from django.shortcuts import render,redirect
from .models import datas

# Create your views here.

def home (request):
    mydata=datas.objects.all()
    if(mydata!=''):
        return render(request,'home.html',{'Datas':mydata}) 
    else:
        return render(request,"home.html")


def addData (request):
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        address=request.POST['address']
        contact=request.POST['contact']
        mail=request.POST['mail']
        
        obj=datas()
        obj.Name=name
        obj.Age=age
        obj.Address=address
        obj.Contact=contact
        obj.Mail=mail
        obj.save()
        mydata=datas.objects.all()
        return redirect('home')
    return render(request,"home.html")


def updateData (request,id): 
    mydata=datas.objects.get(id=id)
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        address=request.POST['address']
        contact=request.POST['contact']
        mail=request.POST['mail']
        
        mydata.Name=name
        mydata.Age=age
        mydata.Address=address
        mydata.Contact=contact
        mydata.Mail=mail
        mydata.save()
        return redirect('home')
    return render(request,'updata.html',{'data':mydata})



def deleteData (request,id):
    mydata=datas.objects.get(id=id)  #object(8)
    mydata.delete()
    return redirect('home')
    
    
    








# step1

# def home (request):
#     if request.method=='POST':
#         name=request.POST['name']
#         age=request.POST['age']
#         address=request.POST['address']
#         contact=request.POST['contact']
#         mail=request.POST['mail']
        
#         obj=datas()
#         obj.Name=name
#         obj.Age=age
#         obj.Address=address
#         obj.contact=contact
#         obj.mail=mail
#         obj.save()
      
#     return render(request,"home.html")


# step 2

# def home (request):
#     mydata=datas.objects.all()
#     if(mydata!=''):
#         return render(request,'home.html',{'Datas':mydata}) 
#     else:
#         return render(request,"home.html")


# def addData (request):
#     if request.method=='POST':
#         name=request.POST['name']
#         age=request.POST['age']
#         address=request.POST['address']
#         contact=request.POST['contact']
#         mail=request.POST['mail']
        
#         obj=datas()
#         obj.Name=name
#         obj.Age=age
#         obj.Address=address
#         obj.contact=contact
#         obj.mail=mail
#         obj.save()
#         mydata=datas.objects.all()
#         return redirect('home')
#     return render(request,"home.html")

