from django.urls import path
from . import views


urlpatterns = [
    path('',views.welcome,name='welcome'),
    path('sit',views.sit,name='sit'),
    path('academic',views.sit,name='academic'),
    
   
]