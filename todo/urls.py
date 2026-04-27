from django.urls import  include,path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',views.landing, name='home'),
    path('discover/',views.discover, name='discover'),
    path('tasks/',views.mytasks, name='mytasks'),
    path('login/',views.userlogin, name='login'),
    path('usermanuallogin/',views.userManualLogin, name='manuallogin'),
    path('signup/',views.signup, name='signup'),
    path('logout/',views.userlogout, name='logout'),
    path('genai/',views.genai, name='genai'),
    path('accepttask/',views.acceptTask, name='accepttask'),
    path('userhome/deletetask',views.deleteTask, name='deletetask'),
    # path('tasks/<username>',views.mytasks, name='mytasks'),
    
    # path('profile/',views.profile, name='profile'),
]