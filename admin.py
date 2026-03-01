from django.contrib import admin
from .models import board, topic, post
admin.site.register(board)
admin.site.register(topic)
admin.site.register(post)