from django.shortcuts import render
from.models import *

# Create your views here.
def all_emp(req):
    data=Employee.objects.all()
    print(data.query)
    for i in data:
        data=Employee.objects.select_related('e_branch')
        print(i.e_name,i.e_email,i.e_branch)
