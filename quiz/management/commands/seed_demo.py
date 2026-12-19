"""Seed demo data: a demo user plus two sample quizzes. Safe to re-run."""
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from quiz.models import Choice, Question, Quiz

SAMPLE_QUIZZES = [
    {
        "title": "Python Basics",
        "description": "Core Python concepts: data types, functions and OOP.",
        "questions": [
            ("Which keyword is used to define a function in Python?",
             ["func", "def", "function", "lambda"], 1),
            ("Which of these is an immutable data type in Python?",
             ["list", "dict", "tuple", "set"], 2),
            ("What does len([1, 2, 3]) return?",
             ["2", "3", "4", "Error"], 1),
            ("Which symbol is used for comments in Python?",
             ["//", "/* */", "#", "--"], 2),
            ("Which method is called when an object is created from a class?",
             ["__init__", "__main__", "__str__", "constructor"], 0),
        ],
    },
    {
        "title": "Machine Learning Basics",
        "description": "Fundamentals of ML: supervised learning, overfitting and evaluation.",
        "questions": [
            ("Which of these is a supervised learning task?",
             ["Clustering", "Classification", "Dimensionality reduction", "Association rules"], 1),
            ("Overfitting means the model...",
             ["Performs well on training data but poorly on unseen data",
              "Performs poorly on both training and test data",
              "Has too little training data",
              "Trains too slowly"], 0),
            ("Which library is commonly used to build neural networks in Python?",
             ["NumPy", "TensorFlow", "Pandas", "Matplotlib"], 1),
            ("Accuracy is best described as...",
             ["Correct predictions divided by total predictions",
              "True positives divided by false positives",
              "Training time divided by epochs",
              "Number of features divided by samples"], 0),
            ("Which algorithm is used for classification?",
             ["K-Means", "Linear Regression", "Logistic Regression", "PCA"], 2),
        ],
    },
]


class Command(BaseCommand):
    help = "Create demo user (student / demo12345) and sample quizzes"

    def handle(self, *args, **options):
        user_model = get_user_model()
        user, created = user_model.objects.get_or_create(username="student")
        if created:
            user.set_password("demo12345")
            user.save()
            self.stdout.write("Created demo user: student / demo12345")

        for quiz_data in SAMPLE_QUIZZES:
            quiz, created = Quiz.objects.get_or_create(
                title=quiz_data["title"],
                defaults={"description": quiz_data["description"]},
            )
            if not created:
                self.stdout.write(f"Quiz already exists: {quiz.title}")
                continue
            for order, (text, choices, correct_index) in enumerate(quiz_data["questions"], start=1):
                question = Question.objects.create(quiz=quiz, text=text, order=order)
                Choice.objects.bulk_create([
                    Choice(question=question, text=choice, is_correct=(i == correct_index))
                    for i, choice in enumerate(choices)
                ])
            self.stdout.write(f"Created quiz: {quiz.title} ({len(quiz_data['questions'])} questions)")

        self.stdout.write(self.style.SUCCESS("Demo data ready."))
