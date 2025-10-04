from django.urls import path
from .views import MyProfile
urlpatterns = [
    path('myprofile/', MyProfile.as_view(), name='myprofile'),
]