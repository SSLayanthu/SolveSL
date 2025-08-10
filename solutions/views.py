from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .models import Solution
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, get_object_or_404
from .forms import SolutionForm
from challenges.models import Challenge


def solution_list(request: HttpRequest) -> HttpResponse:
    solutions = Solution.objects.select_related('challenge', 'author').order_by('-votes', '-created_at')
    return render(request, 'solutions/solution_list.html', {"solutions": solutions})


@login_required
def solution_create(request: HttpRequest, challenge_id: int) -> HttpResponse:
    challenge = get_object_or_404(Challenge, pk=challenge_id)
    if request.method == 'POST':
        form = SolutionForm(request.POST)
        if form.is_valid():
            solution: Solution = form.save(commit=False)
            solution.challenge = challenge
            solution.author = request.user
            solution.save()
            return redirect('solution_list')
    else:
        form = SolutionForm()
    return render(request, 'solutions/solution_form.html', {"form": form, "challenge": challenge})


@login_required
def solution_vote(request: HttpRequest, solution_id: int) -> HttpResponse:
    solution = get_object_or_404(Solution, pk=solution_id)
    solution.votes = (solution.votes or 0) + 1
    solution.save(update_fields=['votes'])
    return redirect('solution_list')

# Create your views here.
