from django.contrib import admin
from django.db.models import Sum
from django.shortcuts import render
from django.urls import include, path
from django.utils import timezone

from polls.models import Choice, Question


def home(request):
    latest_questions = Question.objects.filter(
        pub_date__lte=timezone.now()
    ).order_by("-pub_date")[:5]
    question_count = Question.objects.filter(pub_date__lte=timezone.now()).count()
    choice_count = Choice.objects.count()
    total_votes = Choice.objects.aggregate(total=Sum("votes"))["total"] or 0
    return render(request, "home.html", {
        "latest_questions": latest_questions,
        "question_count": question_count,
        "choice_count": choice_count,
        "total_votes": total_votes,
    })


urlpatterns = [
    path("", home, name="home"),
    path("polls/", include("polls.urls")),
    path("admin/", admin.site.urls),
    path("__debug__/", include("debug_toolbar.urls")),
]

