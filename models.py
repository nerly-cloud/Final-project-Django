from django.conf import settings
from django.db import models
from django.urls import reverse
class board(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=400)
    class Meta:
        ordering = ['name']
    def __str__(self): 
        return self.name
    def get_absolute_url(self):
        return reverse('board_topics', kwargs={'pk': self.pk})
class topic(models.Model):
    board = models.ForeignKey(board, related_name='topics', on_delete=models.CASCADE)
    subject = models.CharField(max_length=255)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='topics', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["updated_at"]
    def __str__(self):
        return self.subject
    def get_absolute_url(self):
        return reverse('topic_posts', kwargs={'pk': self.board.pk, 'topic_pk': self.pk})
class post(models.Model):
    topic = models.ForeignKey(topic, related_name='posts', on_delete=models.CASCADE)
    message = models.TextField(max_length=4000)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='posts', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, related_name='+', on_delete=models.CASCADE)
    updated_at = models.DateTimeField(null=True)
    class Meta:
        ordering = ["created_at"]
    def __str__(self):
        return f"post by {self.created_by} on {self.created_at:%Y-%m-%d %H:%M}"