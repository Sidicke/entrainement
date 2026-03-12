from django.shortcuts import render
from rest_framework import generics
from .models import Room,OccupiedDate,User
from .serializers import Roomserializers,OccupiedDateserializers,Userserializers
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.exceptions import PermissionDenied
from rest_framework.reverse import reverse
from rest_framework.decorators import api_view 
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from .permission import isAdminReadOnly
from rest_framework import permissions




# Create your views here.
@api_view(['GET'])
def api_root(request,format=None):

    return Response({
        'room':reverse('room-list',request=request,format=format)
    })
class Roomlist(generics.ListCreateAPIView):
    queryset=Room.objects.all()
    serializer_class= Roomserializers
    permission_classes=[isAdminReadOnly]
class Roomdetails(generics.RetrieveUpdateDestroyAPIView):
    queryset=Room.objects.all()
    serializer_class=Roomserializers
    permission_classes=[isAdminReadOnly]
class OccupiedDatelist(generics.ListCreateAPIView):
    queryset=OccupiedDate.objects.all()
    serializer_class=OccupiedDateserializers
    permission_classes=[permissions.IsAuthenticatedOrReadOnly]
    def get_queryset(self):
        user=self.request.user
        if not user.is_superuser or not user.is_staff:
            return OccupiedDate.objects.filter(user=user)
        return super().get_queryset()
class OccupiedDatedetails(generics.RetrieveUpdateDestroyAPIView):
    queryset=OccupiedDate.objects.all()
    serializer_class=OccupiedDateserializers
    permission_classes=[isAdminReadOnly]
class Userlist(generics.ListAPIView):
    queryset=User.objects.all()
    serializer_class= Userserializers
    def get_queryset(self):
        user=self.request.user
        if user.is_staff or user.is_superuser:
            return User.objects.all()
        else:
            return User.objects.filter(id=user.id)
class Userdetails(generics.RetrieveAPIView):
    queryset=User.objects.all()
    serializer_class= Userserializers
    def get_object(self):
        user=self.request.user
        obj=super().get_object()
        if obj==user or user.is_staff or user.is_superuser:
            return obj
        else:
            raise permissions.PermissionDenied("You're not allowed to to acces users list")
class Register(generics.CreateAPIView):
    queryset=User.objects.all()
    serializer_class=Userserializers
    def perform_create(self, serializer):
        user=serializer.save()
        token,created=Token.objects.get_or_create(user=user)
        self.response_data={
            'user':{
                'id':user.id,
                'username':user.email,
                'email':user.email,
                'full_name':user.full_name
            },
            'token':token.key
        }
    def create(self, request, *args, **kwargs):
        super().create(request, *args, **kwargs)
        return Response(self.response_data)
class Login(APIView):
    def post(self,request,*args,**kwargs):
        username=request.data.get('username')
        password=request.data.get('password')
        user=authenticate(username=username,password=password)
        if user is None :
            raise AuthenticationFailed('Invalid username or password')
        token,created=Token.objects.get_or_create(user=user)
        self.response_data={
            'user':{
                'id':user.id,
                'username':user.email,
                'email':user.email,
                'full_name':user.full_name
            },
            'token':token.key
        }



    
     
