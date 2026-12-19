from django.urls import path

from . import views

urlpatterns = [
    path("auth/register", views.register, name="api-register"),
    path("auth/login", views.login_view, name="api-login"),
    path("auth/logout", views.logout_view, name="api-logout"),
    path("auth/me", views.me, name="api-me"),
    path("quizzes/", views.quiz_list, name="api-quiz-list"),
    path("quizzes/<int:quiz_id>/", views.quiz_detail, name="api-quiz-detail"),
    path("quizzes/<int:quiz_id>/submit", views.submit_quiz, name="api-quiz-submit"),
    path("my-results/", views.my_results, name="api-my-results"),
]
