from django.shortcuts import render,get_object_or_404,redirect
from .models import Student,Course,Fees
from django.core.paginator import Paginator
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum


# Create your views here.
def index(req):
    query = req.GET.get('q')
    courses = Course.objects.all()
    if query:
        students = Student.objects.filter(name__icontains = query)

    else:
        students = Student.objects.all()

        paginator = Paginator(students,5)
        page_number = req.GET.get('page')
        students = paginator.get_page(page_number)

    return render(req,'index.html',{'students':students,'courses':courses})

@login_required
def add_student(req):
    courses = Course.objects.all()
    context = {
        'courses' : courses 
    }
    if req.method == 'POST':
        name = req.POST.get('name')
        last_name = req.POST.get('last_name')
        age = req.POST.get('age')
        image = req.FILES.get('image')
        mobile = req.POST.get('mobile')
        email = req.POST.get('email')
        gender = req.POST.get('gender')

        Student.objects.create(name=name,age=age,image=image,last_name=last_name,mobile=mobile,email=email,gender=gender)
        print('Image',image)
        messages.success(req,'Student add successfully')

        return redirect('/total_student/')
    
    
    return render(req,'add_student.html',context)

@login_required
def edit(req,id):
    students = get_object_or_404(Student,id=id)

    if req.method=='POST':
        students.name = req.POST.get('name')
        students.age = req.POST.get('age')
        if req.FILES.get('image'):  # ✅ Safe image check
            students.image = req.FILES.get('image')

        students.save()
        return redirect('/total_student/')
    
    return render(req,'edit.html',{'students':students})

def add_fees(req):
    fees = Fees.objects.all()
    students = Student.objects.all()

    context = {
        'fees' : fees,
        'student' : students
    }

    if req.method == 'POST':
        student_id = req.POST.get('student')
        amount = req.POST.get('amount')
        payment_date = req.POST.get('payment_date')
        payment_method = req.POST.get('payment_method')

        student = Student.objects.get(id=student_id)

        Fees.objects.create(student=student,amount=amount,payment_method=payment_method,payment_date=payment_date)

        messages.success(req,'Fees added successfully')
        return redirect('/')

    # print(fees)
    return render(req,'add_fees.html',context)




@login_required
def delete_student(req,id):
    student = get_object_or_404(Student,id=id)
    student.delete()
    return redirect('/total_student/')

def register(req):
    if req.method=='POST':
        username = req.POST.get('username')
        password = req.POST.get('password')

        User.objects.create_user(username=username, password=password)

        return redirect('/')
    
    return render(req,'register.html')

def user_login(req):
    if req.method=='POST':
        username = req.POST.get('username')
        password = req.POST.get('password')

        user = authenticate(req,username=username,password=password)

        if not username or not password:
            print("No user")
            return render(req, 'login.html', {'error': 'Enter all fields'})

        if user is not None:
            login(req,user)
            print("login")
            return redirect('/')
        else:
            print('else')
            return render(req,'login.html',{'error':'Invalid username or password'})
        
    return render(req,'login.html')

def user_logout(req):
    logout(req)
    return redirect('/login/')


def front(req):
    student = Student.objects.count()
    fees = Fees.objects.count()

    total_fees_collected = (
        Fees.objects.aggregate(total=Sum('amount'))['total']
        or 0
    )


    context = {
        'total_fees_collected' : total_fees_collected,
        'total_student' : student,
        'fees' : fees
    }



    return render(req,'front.html',context)

def about_us(req):
    return render(req,'about_us.html')

def nav(req):
    return render(req,'nav.html')


def show_fees(req):
    fees = Fees.objects.all()
    context = {
        'fees' : fees
    }
    return render(req,'show_fees.html',context)