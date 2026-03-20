from rest_framework import serializers

# Create your serializers here.
class Stu_serializers(serializers.Serializer):
    
    Name=serializers.CharField(max_length=20)
    Email=serializers.EmailField()
    Contact=serializers.BigIntegerField()
    City=serializers.CharField(max_length=20)