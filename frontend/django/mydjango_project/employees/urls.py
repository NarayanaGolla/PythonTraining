from django.urls import path
from .views import hello_world
from employees import views

urlpatterns = [
    path('hello', hello_world),
    path('', views.home, name='home'),
    path('blog/', views.blog, name='blog'),
    path('blogpost/<str:slug>', views.blogpost, name='blogpost'),
    path('contact/', views.contact, name='contact')
]