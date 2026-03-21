from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework.renderers import JSONRenderer
from django.http import HttpResponse
import io
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
@csrf_exempt
def student(req):
    '''Deserializer'''
    if req.method=="POST":
        data =req.body
        stream=io.BytesIO(data)
        p_data= JSONParser().parse(stream)
        serializers=Stu_serializers(data=p_data)
        if serializers.is_valid():
            serializers.save()
            return HttpResponse({"msg":"Object created"},content_type='application/json')
        else:
            data=JSONRenderer().render(serializers.errors)
            return HttpResponse(data,content_type='application/json')
     
    '''Serializer'''
    data=Student.objects.all()
    serializers=Stu_serializers(data,many=True)
    print(serializers)
    print(serializers.data)
    
    json = JSONRenderer().render(serializers.data)
    print(json)
    return HttpResponse(json,content_type='application/json')


