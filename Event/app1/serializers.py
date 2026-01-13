from rest_framework  import serializers
from app1.models import Events
from django.contrib.auth.models import User
class EventsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Events
        fields = '__all__'

class EventViewSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username','email','password']
    def create(self,validated_data):
         user=User.objects.create_user(**validated_data)
         return user