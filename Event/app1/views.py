from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.views import APIView
from app1.models import Events
from rest_framework .response import Response
from rest_framework import status
from app1.serializers import EventsSerializer,EventViewSerializer
from django.contrib.auth.models import User
# from rest_framework.permissions import IsAuthenticated
class EventViewSet(viewsets.ModelViewSet):
    # permission_class=[IsAuthenticated]
    queryset = Events.objects.all()
    serializer_class = EventsSerializer
class RegisterView(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = EventViewSerializer
class LogoutView(APIView):
    def get(self, request):
        self.request.user.auth_token.delete()
        return Response({'message':'logout successfully'},status=status.HTTP_200_OK)
