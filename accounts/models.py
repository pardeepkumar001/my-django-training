from django.db import models 
from django.contrib.auth.models import AbstractUser
from .constants import *

class User(AbstractUser):
  email = models.EmailField()
    

from django.conf import settings 
class Post(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='posts/')
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.description[:30]}"    

    


    



     