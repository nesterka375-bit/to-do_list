import time
from datetime import timedelta

from django.test import TestCase
from django.urls import resolve, reverse
from django.utils import timezone

from list.forms import TagForm, TaskForm
from list.models import Tag, Task
from list.views import TagCreateView, TagDeleteView, TagUpdateView, TagsListView, TaskCreateView, TaskDeleteView, TaskUpdateView, change_complete_button, index


class TagModelTests(TestCase):
    def test_return_tag_name(self):
        tag = Tag.objects.create(name="work")
        self.assertEqual(str(tag), "work")

    def test_defaults_ordering(self):
        c = Tag.objects.create(name="c")
        a = Tag.objects.create(name="a")
        b = Tag.objects.create(name="b")

        tags = list(Tag.objects.all())
        self.assertEqual(tags, [a, b, c])


class TaskModelTests(TestCase):
    def test_create_task_defaults(self):
        task = Task.objects.create(content="Buy vegetables")

        self.assertEqual(task.content, "Buy vegetables")
        self.assertFalse(task.is_complete)
        self.assertIsNone(task.deadline)
        self.assertIsNotNone(task.datetime)

    def test_create_task_with_deadline_and_tags(self):
        home = Tag.objects.create(name="home")
        shop = Tag.objects.create(name="shop")
        deadline = timezone.now() + timedelta(days=1)
        task = Task.objects.create(
            content="Order coffee",
            deadline=deadline,
            is_complete=True,
        )
        task.tags.add(home, shop)
        self.assertTrue(task.is_complete)
        self.assertEqual(task.deadline, deadline)
        self.assertEqual(list(task.tags.all()), [home, shop])

    def test_str_representation_with_and_without_tags(self):
        task = Task.objects.create(content="Write tests")
        self.assertEqual(
            str(task),
            "Write tests. Complete: False. Tags: ",
        )

        dev = Tag.objects.create(name="dev")
        urgent = Tag.objects.create(name="urgent")
        task.tags.add(dev, urgent)
        self.assertEqual(
            str(task),
            "Write tests. Complete: False. Tags: dev, urgent",
        )

    def test_default_ordering_by_is_complete_and_newest_datetime(self):
        older_incomplete = Task.objects.create(content="Older incomplete", is_complete=False)
        time.sleep(0.1)
        newer_incomplete = Task.objects.create(content="Newer incomplete", is_complete=False)
        time.sleep(0.1)
        older_completed = Task.objects.create(content="Older completed", is_complete=True)
        time.sleep(0.1)
        newer_completed = Task.objects.create(content="Newer completed", is_complete=True)

        ordered_tasks = list(Task.objects.all())
        self.assertEqual(
            ordered_tasks,
            [
                newer_incomplete,
                older_incomplete,
                newer_completed,
                older_completed,
            ],
        )

class TaskViewsTest(TestCase):
    def setUp(self):
        self.tag = Tag.objects.create(name="Study")
        self.task = Task.objects.create(
            content="Django tests",
            is_complete=False,
        )
        self.task.tags.add(self.tag)

    def test_index(self):
        url = reverse("list:index")
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "list/index.html")

    def test_task_create(self):
        url = reverse("list:task_form")
        data = {
            "content": "New task",
            "tags": [self.tag.id],
        }
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("list:index"))
        self.assertTrue(Task.objects.filter(content="New task").exists())

    def test_task_update(self):
        url = reverse("list:task_form", kwargs={"pk": self.task.pk})
        data = {
            "content": "Updated task",
            "tags": [self.tag.id],
        }
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("list:index"))
        self.task.refresh_from_db()
        self.assertEqual(self.task.content, "Updated task")

    def test_task_delete(self):
        url = reverse("list:confirm_delete", kwargs={"pk": self.task.pk})
        response = self.client.post(url)

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("list:index"))
        self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())

    def test_change_complete_button(self):
        url = reverse("list:change_complete_button", kwargs={"pk": self.task.pk})
        
        response = self.client.post(url)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("list:index"))
        self.task.refresh_from_db()
        self.assertTrue(self.task.is_complete)

        self.client.post(url)
        self.task.refresh_from_db()
        self.assertFalse(self.task.is_complete)


class TagViewsTest(TestCase):
    def setUp(self):
        self.tag = Tag.objects.create(name="Children")

    def test_tags_list(self):
        url = reverse("list:tags")
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "list/tags.html")

    def test_tag_create(self):
        url = reverse("list:tag_form")
        response = self.client.post(url, {"name": "Home"})

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("list:tags"))
        self.assertTrue(Tag.objects.filter(name="Home").exists())

    def test_tag_update(self):
        url = reverse("list:tag_form", kwargs={"pk": self.tag.pk})
        response = self.client.post(url, {"name": "Job"})

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("list:tags"))
        self.tag.refresh_from_db()
        self.assertEqual(self.tag.name, "Job")

    def test_tag_delete(self):
        url = reverse("list:tag_confirm_delete", kwargs={"pk": self.tag.pk})
        response = self.client.post(url)

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("list:tags"))
        self.assertFalse(Tag.objects.filter(pk=self.tag.pk).exists())


class UrlsTests(TestCase):
    def test_index_url(self):
        url = reverse("list:index")
        self.assertEqual(url, "/list/")
        self.assertEqual(resolve(url).func, index)

    def test_task_create_url(self):
        url = reverse("list:task_form")
        self.assertEqual(url, "/list/create/")
        self.assertEqual(resolve(url).func.view_class, TaskCreateView)

    def test_task_update_url(self):
        url = reverse("list:task_form", kwargs={"pk": 1})
        self.assertEqual(url, "/list/1/update/")
        self.assertEqual(resolve(url).func.view_class, TaskUpdateView)

    def test_task_delete_url(self):
        url = reverse("list:confirm_delete", kwargs={"pk": 1})
        self.assertEqual(url, "/list/1/delete/")
        self.assertEqual(resolve(url).func.view_class, TaskDeleteView)

    def test_tags_list_url(self):
        url = reverse("list:tags")
        self.assertEqual(url, "/list/tags/")
        self.assertEqual(resolve(url).func.view_class, TagsListView)

    def test_tag_create_url(self):
        url = reverse("list:tag_form")
        self.assertEqual(url, "/list/tags/create/")
        self.assertEqual(resolve(url).func.view_class, TagCreateView)

    def test_tag_update_url(self):
        url = reverse("list:tag_form", kwargs={"pk": 1})
        self.assertEqual(url, "/list/tags/1/update/")
        self.assertEqual(resolve(url).func.view_class, TagUpdateView)

    def test_tag_delete_url(self):
        url = reverse("list:tag_confirm_delete", kwargs={"pk": 1})
        self.assertEqual(url, "/list/tags/1/delete/")
        self.assertEqual(resolve(url).func.view_class, TagDeleteView)

    def test_change_complete_button_url(self):
        url = reverse("list:change_complete_button", kwargs={"pk": 1})
        self.assertEqual(url, "/list/1/change/")
        self.assertEqual(resolve(url).func, change_complete_button)


class TaskFormTests(TestCase):
    def setUp(self):
        self.tag = Tag.objects.create(name="Home")

    def test_task_form_valid_data(self):
        deadline = timezone.now() + timedelta(days=1)
        form = TaskForm(
            data={
                "content": "Clean the rooms",
                "deadline": deadline.strftime("%Y-%m-%dT%H:%M"),
                "is_complete": True,
                "tags": [self.tag.id],
            }
        )
        self.assertTrue(form.is_valid())

    def test_task_form_minimal_valid_data(self):
        form = TaskForm(data={"content": "Feed the dogs"})
        self.assertTrue(form.is_valid())

    def test_task_form_invalid_when_content_empty(self):
        form = TaskForm(data={"content": ""})
        self.assertFalse(form.is_valid())

    def test_task_form_widgets_and_attrs(self):
        form = TaskForm()

        self.assertEqual(
            form.fields["content"].widget.attrs.get("class"),
            "form-control",
        )
        self.assertEqual(
            form.fields["content"].widget.attrs.get("placeholder"),
            "Enter content",
        )
        self.assertEqual(
            form.fields["deadline"].widget.input_type,
            "datetime-local",
        )
        self.assertEqual(
            form.fields["deadline"].widget.attrs.get("class"),
            "form-control",
        )
        self.assertEqual(
            form.fields["is_complete"].widget.attrs.get("class"),
            "form-check-input",
        )
        self.assertEqual(
            form.fields["tags"].widget.attrs.get("class"),
            "form-select",
        )
        self.assertEqual(
            form.fields["tags"].widget.attrs.get("size"),
            8,
        )


class TagFormTests(TestCase):
    def test_tag_form_valid_data(self):
        form = TagForm(data={"name": "Personal"})
        self.assertTrue(form.is_valid())

    def test_tag_form_invalid_when_name_empty(self):
        form = TagForm(data={"name": ""})
        self.assertFalse(form.is_valid())
        self.assertIn("name", form.errors)

    def test_tag_form_widgets_and_attrs(self):
        form = TagForm()

        self.assertEqual(
            form.fields["name"].widget.attrs.get("class"),
            "form-control",
        )
        self.assertEqual(
            form.fields["name"].widget.attrs.get("placeholder"),
            "Enter tag's name",
        )
