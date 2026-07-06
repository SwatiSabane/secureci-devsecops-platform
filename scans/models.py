from django.db import models
from django.contrib.auth.models import User
from repositories.models import Repository


class Scan(models.Model):

    STATUS_CHOICES = [
        ("Running", "Running"),
        ("Completed", "Completed"),
        ("Failed", "Failed"),
    ]

    repository = models.ForeignKey(
        Repository,
        on_delete=models.CASCADE
    )

    scan_type = models.CharField(
        max_length=50,
        default="Bandit"
    )

    started_at = models.DateTimeField(
        auto_now_add=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Running"
    )

    report_file = models.TextField(
        blank=True
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.repository.name} - {self.scan_type}"
    


class Finding(models.Model):

    SEVERITY_CHOICES = [
        ("LOW", "LOW"),
        ("MEDIUM", "MEDIUM"),
        ("HIGH", "HIGH"),
    ]

    scan = models.ForeignKey(
        Scan,
        on_delete=models.CASCADE,
        related_name="findings"
    )

    file_name = models.CharField(max_length=500)

    line_number = models.IntegerField()

    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES
    )

    issue = models.TextField()

    confidence = models.CharField(
        max_length=20,
        blank=True
    )

    test_id = models.CharField(
        max_length=50,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.severity} - {self.issue[:50]}"