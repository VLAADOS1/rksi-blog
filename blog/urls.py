from django.contrib import admin
from django.urls import include, path
from django.http import HttpResponse
from blogs import views

urlpatterns = [
    path("", views.home, name="home"),
    path("posts/new/", views.create, name="post_create"),
    path("posts/<int:post_id>/edit/", views.edit, name="post_edit"),
    path("users/", include("users.urls")),
    path("admin/", admin.site.urls),
    path("health/", lambda request: HttpResponse("ok", content_type="text/plain"), name="health"),
]
