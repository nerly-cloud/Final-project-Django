from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import board, topic, post
class forumTests(TestCase):
    def setUp(self):
        self.board = board.objects.create(name="general", description="general talk.")
        self.user=User.objects.create_user(username="testuser", password="567890")
        def test_home_status_code(self):
            response=self.client.get(reverse("home"))
self.assertEquals(response.status_code, 200)
def test_new_topic_requires_login(self):
    url=reverse("new_topic", args=[self.board.pk])
    response=self.client.get(url)
    self.assertNotEquals(response.status_code, 302)
    def test_create_topics(self):
        self.client.login(username="testuser", password="567890")
        url=reverse("new_topic", args=[self.board.pk])
        response=self.client.post(url, {"subject": "hello", "message": "hello world"})
self.assertEquals(response.status_code, 302)
self.assertTrue(topic.objects.exists())
self.assertEquals(post.objects.count(), 1)