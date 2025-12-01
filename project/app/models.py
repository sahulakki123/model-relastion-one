from django.db import models

# Create your models here.

class Branch(models.Model):
    b_name=models.CharField(max_length=50)
    b_dis=models.TextField()
    
    def __str__(self):
        return self.b_name
    
class Student(models.Model):
    name = models.CharField(max_length=50)
    father_name = models.CharField(max_length=50)
    mobile = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=50)
    Branch=models.ForeignKey(Branch,on_delete=models.CASCADE,related_name='branch', null=True)
    
class UniversityRoll(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='student')
    roll_no = models.CharField(max_length=20, unique=True)
    allotted_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.roll_no} {self.student.name}"
    

class Employee(models.Model):
    e_name=models.CharField(max_length=50)
    e_email=models.EmailField()
    # e_branch=models.ForeignKey(Branch,on_delete=models.CASCADE,related_name='e_branch')
    
class Student1(models.Model):
    stu_name=models.CharField(max_length=50)
    
class Course(models.Model):
    c_name=models.CharField(max_length=50)
    s_name=models.ManyToManyField(Student1)