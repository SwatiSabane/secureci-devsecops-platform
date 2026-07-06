from django.db import models
from django.contrib.auth.models import User


class Repository(models.Model):

    STATUS_CHOICES = [
    ("Pending", "Pending"),
    ("Cloning", "Cloning"),
    ("Cloned", "Cloned"),
    ("Scanning", "Scanning"),
    ("Completed", "Completed"),
    ("Failed", "Failed"),
]

    name = models.CharField(max_length=200)

    github_url = models.URLField()

    branch = models.CharField(
        max_length=100,
        default="main"
    )

    status = models.CharField(
    max_length=20,
    choices=STATUS_CHOICES,
    default="Pending"
)

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    last_scan = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name