from django.shortcuts import render,redirect
from django.contrib.auth.hashers import make_password
import uuid
from django.views import View
from .models import User
from django.contrib.auth import get_user_model
from accounts.models import *

class Signup(View):
  def get(self, request):
        return render(request, 'frontend/signup.html')
    
  def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(email=email).exists():
            return render(request, 'frontend/signup.html', {
                'error': 'Email already exists. Please log in instead.' })

        username = str(uuid.uuid4())[:30] 
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('accounts:signup')
  
from django.contrib.auth import authenticate,login,logout
class Login(View):
    def get(self, request):
            return render(request, 'frontend/login.html')
        
    def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')
     

        try:
             user_obj=User.objects.get(email=email)
             user=authenticate(request,username=user_obj.username,password=password)

        except User.DoesNotExist:
             user=None


        if user is not None:
            login(request, user)
            return redirect('accounts:home')  # Redirect to homepage
        else:
            return redirect('accounts:signup')  # Wrong password or invalid login

class Logout(View):
    def get(self,request,*args,**kwargs):
        logout(request)
        return redirect('accounts:login')

            
from django.contrib.auth.decorators import login_required    
from django.utils.decorators import method_decorator
from .models import Post
from .forms import PostForm



class home(View):
    @method_decorator(login_required)
    def get(self, request):
        form = PostForm()
        posts = Post.objects.order_by('-created_at')
        return render(request, 'frontend/home.html', {'form': form, 'posts': posts})

    def post(self, request):
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('accounts:home')  # or just redirect('/')
        posts = Post.objects.order_by('-created_at')
        return render(request, 'frontend/home.html', {'form': form, 'posts': posts})





from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    # Optional: Only allow the user who created the post to delete it
    if post.user != request.user:
        messages.error(request, "You can't delete someone else's post.")
        return redirect('accounts:home')

    post.delete()
    messages.success(request, "Post deleted successfully.")
    return redirect('accounts:home')



from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Post

@login_required
def editpost(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)

    if request.method == 'POST':
        # Get new description and photo (if provided)
        new_description = request.POST.get('description')
        new_photo = request.FILES.get('photo')

        # Update the post fields
        post.description = new_description or post.description
        if new_photo:
            post.photo = new_photo

        post.save()

        # Redirect back to home page after saving
        return redirect('accounts:home')
