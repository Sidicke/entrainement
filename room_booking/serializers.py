from rest_framework import serializers
from .models import Room,RoomImage,OccupiedDate,User
from django.contrib.auth.hashers import make_password

class RoomImageserializers(serializers.ModelSerializer):
    room=serializers.HyperlinkedRelatedField(
        view_name='room-detail',
        queryset=Room.objects.all(),
    )
    class Meta:
        model=RoomImage
        fields=['id','image','caption','room']
class OccupiedDateserializers(serializers.HyperlinkedModelSerializer):
    room=serializers.HyperlinkedRelatedField(
        view_name='room-detail',
        queryset=Room.objects.all(),
    )
    class Meta:
        model=OccupiedDate
        fields=['id','date','room']
class Roomserializers(serializers.HyperlinkedModelSerializer):
    images=RoomImageserializers(many=True,read_only=True)
    class Meta:
        model=Room
        fields=['url','id','name','type','currency','price_per_nigth','max_occupation','description','images']
class Userserializers(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=User
        fields=['url','id','username','email','password','full_name']
    def validate_pass(self,value):
        return make_password(value)