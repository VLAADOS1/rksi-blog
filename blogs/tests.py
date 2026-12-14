from datetime import timedelta
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import BlogPost

class BlogTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.author = User.objects.create_user(username="author")
        cls.reader = User.objects.create_user(username="reader")
        cls.post = BlogPost.objects.create(owner=cls.author, title="Первая запись", text="Тест")

    def test_public_read(self):
        self.assertContains(self.client.get("/"), self.post.title)

    def test_empty(self):
        BlogPost.objects.all().delete()
        self.assertContains(self.client.get("/"), "Публикаций пока нет.")

    def test_order(self):
        newest = BlogPost.objects.create(owner=self.author, title="Новая", text="Тест")
        BlogPost.objects.filter(pk=self.post.pk).update(date_added=timezone.now() - timedelta(days=1))
        self.assertEqual(list(self.client.get("/").context["posts"]), [newest, self.post])

    def test_guest_cannot_create(self):
        self.assertRedirects(self.client.get("/posts/new/"), "/users/login/?next=/posts/new/")

    def test_assigned_owner(self):
        self.client.force_login(self.reader)
        self.assertRedirects(self.client.post("/posts/new/", {"title": "Новая", "text": "Запись", "owner": self.author.pk}), "/")
        self.assertEqual(BlogPost.objects.get(title="Новая").owner, self.reader)

    def test_owner_edit(self):
        self.client.force_login(self.author)
        url = reverse("post_edit", args=[self.post.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertRedirects(self.client.post(url, {"title": "Обновление", "text": "Текст", "owner": self.reader.pk}), "/")
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Обновление")
        self.assertEqual(self.post.owner, self.author)

    def test_non_owner_cannot_edit(self):
        self.client.force_login(self.reader)
        url = reverse("post_edit", args=[self.post.pk])
        self.assertNotContains(self.client.get("/"), url)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.post(url, {"title": "Нет", "text": "Текст"}).status_code, 404)

    def test_missing_post(self):
        self.client.force_login(self.author)
        self.assertEqual(self.client.get("/posts/999999/edit/").status_code, 404)

    def test_registration_signs_in(self):
        password = "qyb!tY#9uQ@f5fYMa"
        self.assertRedirects(self.client.post("/users/register/", {
            "username": "student", "password1": password, "password2": password,
        }), "/")
        self.assertContains(self.client.get("/"), "student")

    def test_logout_requires_post(self):
        self.client.force_login(self.author)
        self.assertEqual(self.client.get("/users/logout/").status_code, 405)
        self.assertIn("_auth_user_id", self.client.session)
        self.assertRedirects(self.client.post("/users/logout/"), "/")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_admin_can_add_three_posts(self):
        admin = get_user_model().objects.create_superuser(username="admin_demo")
        self.client.force_login(admin)
        for title in ("Первая публикация", "Что такое Django", "Как запустить проект"):
            self.assertEqual(self.client.post(reverse("admin:blogs_blogpost_add"), {
                "title": title, "text": "Учебная заметка", "owner": admin.pk, "_save": "Сохранить",
            }).status_code, 302)
        self.assertEqual(BlogPost.objects.filter(owner=admin).count(), 3)
