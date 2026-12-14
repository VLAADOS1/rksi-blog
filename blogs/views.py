from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BlogPostForm
from .models import BlogPost

def home(request):
    posts = BlogPost.objects.select_related("owner").order_by("-date_added", "-pk")
    return render(request, "home.html", {"posts": posts})

@login_required
def create(request):
    form = BlogPostForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.owner = request.user
        post.save()
        return redirect("home")
    return render(request, "form.html", {"form": form, "title": "Новая публикация", "button": "Опубликовать"})

@login_required
def edit(request, post_id):
    post = get_object_or_404(BlogPost, pk=post_id, owner=request.user)
    form = BlogPostForm(request.POST if request.method == "POST" else None, instance=post)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "form.html", {"form": form, "title": "Редактирование", "button": "Сохранить"})
