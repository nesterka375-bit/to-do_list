from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return f"{self.name}"

    class Meta:
        ordering = ["name"]


class Task(models.Model):
    content = models.CharField(max_length=255)
    datetime = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField(blank=True, null=True)
    is_complete = models.BooleanField(default=False)
    tags = models.ManyToManyField(to=Tag, blank=True, related_name="task")

    def __str__(self):
        return (
            f"{self.content}. "
            f"Complete: {self.is_complete}. "
            f"Tags: {', '.join(tag.name for tag in self.tags.all())}"
        )

    class Meta:
        ordering = ["is_complete", "-datetime"]
