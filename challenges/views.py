from django.shortcuts import render, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .models import Challenge
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .forms import ChallengeForm


def challenge_list(request: HttpRequest) -> HttpResponse:
    challenges = Challenge.objects.filter(status=Challenge.ChallengeStatus.APPROVED).order_by('-created_at')
    return render(request, 'challenges/challenge_list.html', {"challenges": challenges})


def challenge_detail(request: HttpRequest, pk: int) -> HttpResponse:
    challenge = get_object_or_404(Challenge, pk=pk)
    return render(request, 'challenges/challenge_detail.html', {"challenge": challenge})


@login_required
def challenge_create(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = ChallengeForm(request.POST)
        if form.is_valid():
            challenge: Challenge = form.save(commit=False)
            challenge.created_by = request.user
            # New submissions default to pending review
            challenge.status = Challenge.ChallengeStatus.PENDING
            challenge.save()
            return redirect('challenge_detail', pk=challenge.pk)
    else:
        form = ChallengeForm()
    return render(request, 'challenges/challenge_form.html', {"form": form})

# Create your views here.
