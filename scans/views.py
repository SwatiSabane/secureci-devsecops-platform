import os
import json
import subprocess

from datetime import datetime

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect

from repositories.models import Repository
from .models import Scan, Finding


@login_required
def bandit_scan(request, pk):

    repository = get_object_or_404(
        Repository,
        pk=pk,
        created_by=request.user
    )

    clone_path = os.path.join(
        settings.BASE_DIR,
        "repositories",
        "cloned",
        repository.name.replace(" ", "_")
    )

    report_dir = os.path.join(
        settings.BASE_DIR,
        "reports"
    )

    os.makedirs(report_dir, exist_ok=True)

    report_path = os.path.join(
        report_dir,
        f"bandit_{repository.id}.json"
    )

    repository.status = "Scanning"
    repository.save()

    scan = Scan.objects.create(
        repository=repository,
        created_by=request.user,
        status="Running"
    )

    try:

        # Run Bandit
        result = subprocess.run(
            [
                "bandit",
                "-r",
                clone_path,
                "-f",
                "json",
                "-o",
                report_path
            ],
            capture_output=True,
            text=True
        )

        # Bandit return codes:
        # 0 = No issues
        # 1 = Issues found (Normal)
        # >1 = Error

        if result.returncode > 1:
            raise Exception(result.stderr)

        # Save report path
        scan.report_file = report_path

        # Read JSON report
        with open(report_path, "r", encoding="utf-8") as report:

            data = json.load(report)

        # Remove previous findings (optional)
        Finding.objects.filter(scan=scan).delete()

        # Save Findings
        for finding in data.get("results", []):

            Finding.objects.create(

                scan=scan,

                file_name=finding.get("filename", ""),

                line_number=finding.get("line_number", 0),

                severity=finding.get("issue_severity", ""),

                issue=finding.get("issue_text", ""),

                confidence=finding.get("issue_confidence", ""),

                test_id=finding.get("test_id", "")

            )

        repository.status = "Completed"
        repository.save()

        scan.status = "Completed"
        scan.completed_at = datetime.now()
        scan.save()

        messages.success(
            request,
            "Bandit scan completed successfully!"
        )

    except Exception as e:

        repository.status = "Failed"
        repository.save()

        scan.status = "Failed"
        scan.completed_at = datetime.now()
        scan.save()

        messages.error(
            request,
            f"Bandit Scan Failed: {e}"
        )

    return redirect("repository_list")