from django.shortcuts import render
from.models import *

# Create your views here.
def all_emp(req):
    data=Employee.objects.all()
    print(data.query)
    for i in data:
        data=Employee.objects.select_related('e_branch')
        print(i.e_name,i.e_email,i.e_branch)


def reverse_data(req):
    # data=Branch.objects.all()
    # print(data.query)
    # for i in data:
    #     print(i.b_name,i.b_dis,i.employee.all())
    data=Branch.objects.prefetch_related('employee_set')
    print(data.query)
    for i in data:
        print(i.b_name,i.b_dis,i.employee_set.all())
        

def forword(req):
    data=Course.objects.all()
    for i in data:
        print(i.c_name,i.s_name.all())