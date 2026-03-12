from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# Create your models here.
class Room(models.Model):
    Room_types=[
        ('suite','Suite room'),
        ('standard','Standard Room'),
        ('deluxe','Deluxe room')
    ]
    current_price=[
        ('USD','$'),
        ('EUR','€'),
        ('XOF','FCFA')
    ]
    name=models.CharField(max_length=100,default='',blank=True)
    type=models.CharField(max_length=100,choices=Room_types)
    price_per_nigth=models.IntegerField(default=150)
    currency=models.CharField(default='€',choices=current_price,max_length=10)
    max_occupation=models.IntegerField(default=2)
    description=models.CharField(max_length=1000)

    def __str__(self):
        return f"{self.name} ({self.type})"

class RoomImage(models.Model):
    image=models.ImageField(upload_to='rooms_images/')
    caption=models.CharField(max_length=255,blank=True,null=True)
    room=models.ForeignKey(Room,related_name='images',on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.room.name} {self.caption or 'No caption'}"

class OccupiedDate(models.Model):
    room=models.ForeignKey(Room,on_delete=models.CASCADE,related_name='occupied')
    date=models.DateField()
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='booked_date')
    def __str__(self):
        return f"{self.date} -{self.room.name} booked by {self.user.username}"
class User(AbstractUser):
    email=models.EmailField(unique=True)
    full_name=models.CharField(max_length=100,default='')