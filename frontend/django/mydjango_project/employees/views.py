from django.shortcuts import render
from django.http import HttpResponse
from employees.models import Blog

# Create your views here.
def hello_world(request):
    return HttpResponse("Hello, World!")

def home(request):
 return render(request,"index.html")


def blog(request):
 blogs = Blog.objects.all()
 context= {'blogs':blogs}
 return render(request,"bloghome.html",context)


def blogpost(request , slug):
 blog = Blog.objects.filter(slug=slug).first()
 context= {'blog':blog}
# return HttpResponse(f"your are viewing {slug} ")
 return render(request,"blogpost.html",context)

def search(request):
 return render(request,"search.html")


def contact(request):
 return render(request,"contact.html")