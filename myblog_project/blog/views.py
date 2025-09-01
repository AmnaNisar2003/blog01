from django.shortcuts import render
from .models import Post
from django.shortcuts import redirect
# Create your views here

def welcome(request):
    return render(request, 'blog/welcome.html')

def sit(request):
    return render(request, 'blog/sit.html')

def academic(request):
    return render(request, 'blog/academic.html')

def createpost(request):
    return render(request, 'blog/creat.html')

def viewall(request):
    def show_posts(request):
    posts = Post.objects.all()
    return render(request, 'blog/show_posts.html', {'posts': posts})



def create_post(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        category=request.POST['category']
        Post.objects.create(title=title, content=content category=category)
        return redirect('viewall')
    return render(request, 'blog/create.html')

def edit_post(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
         category=request.POST['category']
        Post.objects.create(title=title, content=content category=category)
        return redirect('show_posts')
    return render(request, 'blog/create_post.html')
