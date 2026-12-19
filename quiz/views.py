"""
REST-style JSON API for the Online Testing System.

Auth uses Django's session authentication. The API views are CSRF-exempt so
the React frontend can POST JSON directly (demo setup; add CSRF tokens for
production use).
"""
import json

from django.contrib.auth import authenticate, get_user_model, login, logout
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from .models import Attempt, AttemptAnswer, Quiz

User = get_user_model()


def _body(request):
    try:
        return json.loads(request.body or b"{}")
    except json.JSONDecodeError:
        return {}


def _user_json(user):
    return {"id": user.id, "username": user.username}


# ---------------------------------------------------------------------- auth

@csrf_exempt
@require_POST
def register(request):
    data = _body(request)
    username = (data.get("username") or "").strip()
    password = data.get("password") or ""
    if not username or len(password) < 6:
        return JsonResponse({"error": "Username and a password of at least 6 characters are required."}, status=400)
    if User.objects.filter(username=username).exists():
        return JsonResponse({"error": "Username already taken."}, status=400)
    user = User.objects.create_user(username=username, password=password)
    login(request, user)
    return JsonResponse({"user": _user_json(user)}, status=201)


@csrf_exempt
@require_POST
def login_view(request):
    data = _body(request)
    user = authenticate(request, username=data.get("username"), password=data.get("password"))
    if user is None:
        return JsonResponse({"error": "Invalid username or password."}, status=401)
    login(request, user)
    return JsonResponse({"user": _user_json(user)})


@csrf_exempt
@require_POST
def logout_view(request):
    logout(request)
    return JsonResponse({"status": "logged out"})


@require_GET
def me(request):
    if not request.user.is_authenticated:
        return JsonResponse({"user": None})
    return JsonResponse({"user": _user_json(request.user)})


# ---------------------------------------------------------------------- quizzes

@require_GET
def quiz_list(request):
    quizzes = Quiz.objects.annotate(question_count=Count("questions"))
    return JsonResponse({
        "quizzes": [
            {
                "id": q.id,
                "title": q.title,
                "description": q.description,
                "questionCount": q.question_count,
            }
            for q in quizzes
        ]
    })


@require_GET
def quiz_detail(request, quiz_id):
    """Questions with choices. Correct answers are never sent to the client."""
    quiz = get_object_or_404(Quiz.objects.prefetch_related("questions__choices"), id=quiz_id)
    return JsonResponse({
        "id": quiz.id,
        "title": quiz.title,
        "description": quiz.description,
        "questions": [
            {
                "id": question.id,
                "text": question.text,
                "choices": [{"id": c.id, "text": c.text} for c in question.choices.all()],
            }
            for question in quiz.questions.all()
        ],
    })


@csrf_exempt
@require_POST
def submit_quiz(request, quiz_id):
    """Grade a submission: { "answers": { "<questionId>": <choiceId>, ... } }"""
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required to submit a quiz."}, status=401)
    quiz = get_object_or_404(Quiz.objects.prefetch_related("questions__choices"), id=quiz_id)
    answers = _body(request).get("answers") or {}

    attempt = Attempt.objects.create(user=request.user, quiz=quiz, total=quiz.questions.count())
    score = 0
    breakdown = []
    for question in quiz.questions.all():
        chosen_id = answers.get(str(question.id))
        chosen = next((c for c in question.choices.all() if c.id == chosen_id), None)
        correct = next((c for c in question.choices.all() if c.is_correct), None)
        is_correct = bool(chosen and chosen.is_correct)
        if is_correct:
            score += 1
        AttemptAnswer.objects.create(
            attempt=attempt, question=question, choice=chosen, is_correct=is_correct
        )
        breakdown.append({
            "questionId": question.id,
            "question": question.text,
            "yourChoice": chosen.text if chosen else None,
            "correctChoice": correct.text if correct else None,
            "isCorrect": is_correct,
        })

    attempt.score = score
    attempt.save(update_fields=["score"])
    return JsonResponse({
        "attemptId": attempt.id,
        "quizId": quiz.id,
        "quizTitle": quiz.title,
        "score": score,
        "total": attempt.total,
        "percentage": attempt.percentage,
        "breakdown": breakdown,
    })


@require_GET
def my_results(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required."}, status=401)
    attempts = Attempt.objects.filter(user=request.user).select_related("quiz")
    return JsonResponse({
        "results": [
            {
                "attemptId": a.id,
                "quizId": a.quiz_id,
                "quizTitle": a.quiz.title,
                "score": a.score,
                "total": a.total,
                "percentage": a.percentage,
                "submittedAt": a.submitted_at.isoformat(),
            }
            for a in attempts
        ]
    })
