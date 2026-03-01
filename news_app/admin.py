from multiprocessing.resource_tracker import register

from django.contrib import admin
from .models import Category, Post, ADV

admin.site.register(Category)
admin.site.register(Post)
admin.site.register(ADV)