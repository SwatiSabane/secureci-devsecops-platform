from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
import os
from git import Repo
from django.conf import settings
from django.shortcuts import get_object_or_404
from .models import Repository
from django.contrib import messages
from .forms import RepositoryForm


@login_required
def repository_list(request):

    repositories = Repository.objects.filter(
        created_by=request.user
    )

    return render(
        request,
        "repositories/list.html",
        {
            "repositories": repositories
        }
    )


@login_required
def add_repository(request):

    if request.method == "POST":

        form = RepositoryForm(request.POST)

        if form.is_valid():

            repository = form.save(commit=False)

            repository.created_by = request.user

            repository.save()

            return redirect("repository_list")

    else:

        form = RepositoryForm()

    return render(
        request,
        "repositories/add.html",
        {
            "form": form
        }
    )

from django.contrib import messages

@login_required
def clone_repository(request, pk):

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

    try:

        repository.status = "Cloning"
        repository.save()

        if not os.path.exists(clone_path):

            Repo.clone_from(
                repository.github_url,
                clone_path
            )

        repository.status = "Cloned"
        repository.save()

        messages.success(
            request,
            "Repository cloned successfully!"
        )

    except Exception as e:

        repository.status = "Failed"
        repository.save()

        messages.error(
            request,
            f"Clone failed: {e}"
        )

    return redirect("repository_list")