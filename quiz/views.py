from django.shortcuts import render
from .models import Question, Result

def home(request):

    questions = Question.objects.all()

    if request.method == "POST":

        score = 0

        for q in questions:

            selected = request.POST.get(str(q.id))

            if selected == q.answer:
                score += 1

        username = request.POST.get("username")

        Result.objects.create(
            username=username,
            score=score
        )

        return render(
            request,
            'result.html',
            {
                'score': score,
                'total': questions.count()
            }
        )

    return render(
        request,
        'home.html',
        {'questions': questions}
    )


def leaderboard(request):
    results = Result.objects.order_by('-score')
    return render(request, 'leaderboard.html', {'results': results})