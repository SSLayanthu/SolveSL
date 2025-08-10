from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from challenges.models import Challenge
from solutions.models import Solution


def home(request: HttpRequest) -> HttpResponse:
    total_challenges = Challenge.objects.count()
    approved_challenges = Challenge.objects.filter(status=Challenge.ChallengeStatus.APPROVED).count()
    pending_challenges = Challenge.objects.filter(status=Challenge.ChallengeStatus.PENDING).count()
    total_solutions = Solution.objects.count()

    recent_challenges = (
        Challenge.objects.order_by('-created_at')[:5]
    )
    top_solutions = (
        Solution.objects.select_related('challenge', 'author')
        .order_by('-votes', '-created_at')[:5]
    )

    context = {
        'stats': {
            'total_challenges': total_challenges,
            'approved_challenges': approved_challenges,
            'pending_challenges': pending_challenges,
            'total_solutions': total_solutions,
        },
        'recent_challenges': recent_challenges,
        'top_solutions': top_solutions,
    }
    return render(request, 'core/home.html', context)

# Create your views here.
