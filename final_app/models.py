from django.db import models

# Create your models here.


class Course(models.Model):
    name = models.CharField(max_length=100)
    total_fees = models.DecimalField(max_digits=10,decimal_places=2)
    duration = models.CharField(max_length=50)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    gender_choice = [
        ('male','male'),
        ('female','female'),
        ('other','other'),
    ]
    name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100,blank=True,null=True)
    mobile = models.CharField(max_length=10,unique=True,blank=True,null=True)
    email = models.EmailField(blank=True,null=True)
    gender = models.CharField(max_length=10,choices=gender_choice,null=True,blank=True)
    dob = models.DateField(blank=True,null=True)
    address = models.TextField(blank=True,null=True)
    admission_date = models.DateField(auto_now_add=True,blank=True,null=True)
    course = models.ForeignKey(Course,on_delete=models.CASCADE,blank=True,null=True)
    age = models.IntegerField(blank=True,null=True)
    image = models.ImageField(upload_to='students/',null=True, blank=True)
    # total_fees = models.IntegerField()
    
    # image = models.ImageField(upload_to='students/',null='True',blank='True')

    def __str__(self):
        return f"{self.name} {self.last_name}"

class Fees(models.Model):
    payment_methods = [
        ('cash','cash'),
        ('upi','upi'),
        ('bank','bank')
    ]

    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    # total_amount = models.DecimalField(max_digits=10,decimal_places=2)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    payment_date = models.DateField(auto_now_add=True)
    payment_method = models.CharField(max_length=20,choices=payment_methods)
    remark = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student.name} {self.amount}"
    