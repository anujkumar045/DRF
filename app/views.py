from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse

# Create your views here.
def student(req):
    data=Student.objects.all()
    serializers=Stu_serializers(data,many=True)
    print(serializers)
    print(serializers.data)
    
    json = JSONRenderer().render(serializers.data)
    print(json)
    return HttpResponse(json,content_type='application/json')


