from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("board/<int:pk>/", views.board_topics, name="board_topics"),
    path("board/<int:pk>/new/", views.new_topic, name="new_topic"),
    path("board/<int:board_pk>/topic/<int:topic_pk>/", views.topic_posts, name="topic_posts"),
    path("board/<int:board_pk>/topic/<int:topic_pk>/reply/", views.reply_topic, name="reply_topic"),
    path("post/<int:pk>/edit/", views.edit_post, name="edit_post"),
    path("search/", views.search, name="search"),
    path("signup/", views.signup, name="signup"),
    path("profile/<str:username>/", views.profile, name="profile"),
]