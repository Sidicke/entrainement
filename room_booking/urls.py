from django.urls import path
from room_booking import views
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns=[
    path('',views.api_root,name='api-root'),
    path('rooms/',views.Roomlist.as_view(),name='room-list'),
    path('rooms/<int:pk>/',views.Roomdetails.as_view(),name='room-detail'),
    path('occupied-date/',views.OccupiedDatelist.as_view(),name='occupieddate-list'),
    path('occupied-date/<int:pk>',views.OccupiedDatedetails.as_view(),name='occupieddate-detail'),
    path('users/',views.Userlist.as_view(),name='user-list'),
    path('users/<int:pk>',views.Userdetails.as_view(),name='user-detail'),
    path('login/',views.Login.as_view(),name='login'),
    path('register/',views.Register.as_view(),name='Resgister')
]
urlpatterns=format_suffix_patterns(urlpatterns)

from django.conf import settings
from django.conf.urls.static import static
if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)