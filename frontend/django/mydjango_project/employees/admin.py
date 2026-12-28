from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Author, Post,Blog

admin.site.register(Author)
admin.site.register(Post)
#admin.site.register(Blog)

class BlogAdmin(admin.ModelAdmin):
   class Media:
      css = {
         "all" : ("css/main.css",)
      }

      js = ("js/blog.js",)

# Register your models here.
admin.site.register(Blog , BlogAdmin)