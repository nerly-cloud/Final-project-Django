from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import NewTopicForm, PostForm, profileform, signupform
from .models import board, topic, post
def home(request):
    boards = board.objects.all()
    return render(request, "forum/home.html", {"boards": boards})
def board_topics(request, board_id):
    board_obj = get_object_or_404(board, pk=board_id)
    topics_qs = board_obj.topics.select_related("created_by").all()
    paginator=Paginator(topics_qs, 10)
    page_number=request.GET.get('page')
    topics=paginator.get_page(page_number)
    return render(request, "forum/board_topics.html", {"board": board_obj, "topics": topics})

@login_required
def new_topic(request, board_id):
    board_obj = get_object_or_404(board, pk=board_id)
    if request.method == "POST":
        form=NewTopicForm(request.POST)
        if form.is_valid():
            topic=form.save(commit=False)
            topic.board=board
            topic.created_by=request.user
            topic.save()
            post=post.objects.create(
                message=form.cleaned_data.get("message"),
                created_by=request.user,
                topic=topic
            )
            return redirect("topic_posts", board_id=board.pk, topic_id=topic.pk)
    else:
        form=NewTopicForm()
        return render(request, "forum/new_topic.html", {"board": board, "form": form})
def topic_posts(request, board_id, topic_id):
    get_object_or_404(board, pk=board_id)
    topic_obj = get_object_or_404(topic, pk=topic_id)
    post_qs=topic_obj.posts.select_related("created_by").all()
    paginator=Paginator(post_qs, 10)
    page_number=request.GET.get('page')
    posts=paginator.get_page(page_number)
    return render(request, "forum/topic_posts.html", {"topic": topic_obj, "posts": posts})
@login_required
def reply_topic(request, board_id, topic_id):
    board_obj = get_object_or_404(board, pk=board_id)
    topic_obj = get_object_or_404(topic, pk=topic_id)
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post_obj = form.save(commit=False)
            post_obj.topic = topic_obj
            post_obj.created_by = request.user
            post_obj.save()
            topic_obj.updated_at = timezone.now()
            topic_obj.save()
            return redirect("topic_posts", board_id=board_obj.pk, topic_id=topic_obj.pk)
    else:
        form = PostForm()
    return render(request, "forum/reply_topic.html", {"topic": topic_obj, "form": form})
@login_required
def edit_post(request, board_id, topic_id, post_id):
    board_obj = get_object_or_404(board, pk=board_id)
    topic_obj = get_object_or_404(topic, pk=topic_id)
    post_obj = get_object_or_404(post, pk=post_id)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.updated_by = request.user
            post.updated_at = timezone.now()
            post.save()
            return redirect("topic_posts", board_id=board.pk, topic_id=topic.pk)
    else:
        form = PostForm(instance=post)
    return render(request, "forum/edit_post.html", {"post": post, "form": form})
def search_topics(request):
    query = request.GET.get("q")
    if query:
        topics = topic.objects.filter(
            Q(subject__icontains=query) | Q(posts__message__icontains=query)
        ).distinct()
    else:
        topics = topic.objects.none()
    paginator = Paginator(topics, 10)
    page_number = request.GET.get("page")
    topics_page = paginator.get_page(page_number)
    return render(request, "forum/search_results.html", {"topics": topics_page, "query": query})
def signup(request):
    if request.method == "POST":
        form = signupform(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
        else:
            form = signupform()
            return render(request, "registration/signup.html", {"form": form})
        @login_required
        def edit_profile(request):
            if request.method == "POST":
                form = profileform(request.POST, instance=request.user)
                if form.is_valid():
                    form.save()
                    return redirect("home")
            else:
                form = profileform(instance=request.user)
            return render(request, "registration/edit_profile.html", {"form": form})