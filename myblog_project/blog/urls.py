from django.urls import path
from . import views


urlpatterns = [
    path('',views.welcome,name='welcome'),
    path('sit/',views.sit,name='sit'),
    path('academic/',views.academic,name='academic'),
    path('create/',views.createpost,name='create'),
    path('viewall/',views.viewall,name='viewall'),
   
]