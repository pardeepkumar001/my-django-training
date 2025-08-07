from django.urls import path
from .views import *

app_name = 'accounts'

urlpatterns = [
    path('signup/', Signup.as_view(), name='signup'),
    path('login/', Login.as_view(), name='login'),
    path('logout/', Logout.as_view(), name='logout'),
    path('',home.as_view(), name='home'),  # homepage
    path('delete-post/<int:post_id>/', delete_post, name='delete_post'),
    path('edit/<int:post_id>/', editpost, name='editpost'),

    


]