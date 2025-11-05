from django.shortcuts import render,redirect
from .models import Userdata,Doctorinfo,Doc_reg
from django.contrib import messages
def index(request):
    return render(request,'index.html')

def signup_page(request,method=['GET','POST']):
    if request.method=="POST":
        email = request.POST.get('email_id')
        password1= request.POST.get('password')
        password2= request.POST.get('confirm_password')
        # print(email,password1,password2)
        user = Userdata.objects.filter(email=email) # filters all the same email values
        if user.exists():
            messages.error(request,"email is already taken") # messages is a function in django to produce error messages
        elif password1 != password2:
            messages.error(request,"passwords does not match") 
        else:
            Userdata.objects.create(email=email,password=password1) # it creates a unique account
            return render(request,'login.html') # after doing signup it next goes to the login page
    return render(request,'signup.html')

def login_page(request,method=['GET','POST']):
    if request.method=="POST":
        email = request.POST.get('email_id')
        password1= request.POST.get('password')
        # print(email,password1)
        user = Userdata.objects.filter(email=email,password=password1) # filters all the same email values
        if user.exists():
            return redirect('/main/')

        else:
            messages.error(request,"email password did not match")
            return render(request,'login.html')
            

    return render(request,'login.html')

def main_page(request):
    x= Doctorinfo.objects.all()

    return render(request,'main.html',{'xyz':x})

def register_page(request,methods=['GET','POST']):
    if request.method=='POST':
        doc_na2=request.POST.get('doctorname')
        na2=request.POST.get('name12')
        age2=request.POST.get('age12')
        gender2=request.POST.get('gender12')
        contact2=request.POST.get('contact12')
        date2=request.POST.get('date12')
        problem2=request.POST.get('problem12')
        Doc_reg.objects.create(doc_na=doc_na2,na1=na2,age1=age2,gender1=gender2,contact1=contact2,date1=date2,problem1=problem2)
        return render(request,'success.html')        

    return render(request,'register.html')

def appointment(request,id):
    doc=Doctorinfo.objects.get(id=id)
    return render(request,'register.html',{'doctor':doc})