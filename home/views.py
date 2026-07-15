from django.shortcuts import render,get_object_or_404,redirect
from .models import Student,Account
from .forms import StudentForm,LoginForm

# Create your views here.

def homepage_view(request):

    homepageobj = Student.objects.all()
    return render(request,'homepage.html',{'homepageobj':homepageobj})


def addstudent_view(request):

    if request.method =="POST":
        addstudentobj = StudentForm(request.POST)
        if addstudentobj.is_valid():
            addstudentobj.save()
            return redirect('homepage')



    return render(request,'add_student.html',{'StudentForm':StudentForm})

def deletestudent_view(request):

    

    if request.method == "POST":
        id = request.POST.get('id1')
        deleteobj = get_object_or_404(Student, id = id)
        deleteobj.delete()


    return redirect('homepage')

def editstudent_view (request):

    id = request.GET.get('id2')

    if request.method == "GET":
        obj = get_object_or_404(Student,id = id)
        editobj = StudentForm(instance = obj)
    else:
        obj = get_object_or_404(Student,id = id)
        newform = StudentForm(request.POST,instance = obj)
        if newform.is_valid:
            newform.save()
            return redirect('homepage')
    
    return render(request,'edit_student.html',{'editobj':editobj })
    
def register_view(request):

    if request.method =="POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirmpassword = request.POST.get('confirmpassword')
        if password == confirmpassword:
            credential = Account(email = email, password = password)
            credential.save()
            return redirect('homepage')
      

    return render(request,'register.html')


def login_view(request):

    if request.method == "GET":
        obj = LoginForm() 
    else:
        obj = LoginForm(request.POST)
        if obj.is_valid():
            email =obj.cleaned_data['email']
            password = obj.cleaned_data['password']
            newobj = Account.objects.get(email= email)# fuck oop understand instance attribute, class attribute, class, instance yeti 4 ota kura
            if newobj.password == password:
                return redirect('homepage')




    return render(request,"loginform.html",{'obj':obj})

   
    
        