from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from repositories.models import Repository
from scans.models import Scan, Finding


@login_required
def home(request):

    repositories = Repository.objects.filter(
        created_by=request.user
    ).count()

    scans = Scan.objects.filter(
        created_by=request.user
    ).count()

    findings = Finding.objects.filter(
        scan__created_by=request.user
    )

    total_findings = findings.count()

    high = findings.filter(
        severity="HIGH"
    ).count()

    medium = findings.filter(
        severity="MEDIUM"
    ).count()

    low = findings.filter(
        severity="LOW"
    ).count()

    recent_findings = findings.order_by(
        "-created_at"
    )[:10]

    return render(
        request,
        "dashboard/home.html",
        {
            "repositories": repositories,
            "scans": scans,
            "total_findings": total_findings,
            "high": high,
            "medium": medium,
            "low": low,
            "recent_findings": recent_findings,

            "chart_labels": ["High", "Medium", "Low"],
            "chart_data": [high, medium, low],
        }
    )