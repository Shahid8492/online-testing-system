# Online Testing System

A full-stack web application for conducting online quizzes with user
authentication, test-taking, automatic grading and result evaluation.

Built by **Shahid Azeem**.

## Features

- **User authentication** — register, log in, log out (Django auth, session based).
- **Quiz listing** — browse available quizzes with question counts.
- **Test-taking** — answer multiple-choice questions in the React frontend.
- **Automatic grading** — submit answers, get score, percentage and a
  question-by-question breakdown (correct answers are never sent to the
  browser before submission).
- **My Results** — history of your past attempts.
- **Django Admin** — create/edit quizzes, questions and choices at `/admin/`.
- Sample quizzes (Python Basics, Machine Learning Basics) via a seed command.

## Tech Stack

- **Backend:** Django (Python) — models, auth, REST-style JSON API
- **Frontend:** React (components in `frontend/src/`, served by Django)
- **Database:** SQLite by default for instant local run; **MySQL** supported
  via environment variables (PyMySQL driver)

## Setup & Run

```bash
cd online-testing-system
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo       # demo user + sample quizzes
python manage.py runserver
```

Then open <http://127.0.0.1:8000/>.

### Demo flow

1. Log in with the demo account — **username:** `student`, **password:** `demo12345`
   (or register a new account).
2. Pick a quiz (e.g. *Python Basics*) and click **Start Quiz**.
3. Answer the questions and click **Submit Quiz** to see your score and breakdown.
4. Click **My Results** to see your attempt history.

To add your own quizzes, create an admin user and use Django Admin:

```bash
python manage.py createsuperuser
# then visit http://127.0.0.1:8000/admin/
```

## Using MySQL

Create a database, then set environment variables before running Django
commands (the settings switch to the MySQL backend automatically):

```bash
mysql -u root -p -e "CREATE DATABASE online_testing_db;"
export DB_ENGINE=mysql
export DB_NAME=online_testing_db
export DB_USER=root
export DB_PASSWORD=your-password
export DB_HOST=127.0.0.1
export DB_PORT=3306
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Without `DB_ENGINE=mysql`, the project uses a local SQLite file
(`db.sqlite3`), so it runs with zero database setup.

## API

| Method | Endpoint                          | Auth | Description                          |
|--------|-----------------------------------|------|--------------------------------------|
| POST   | `/api/auth/register`              | –    | Create account + log in              |
| POST   | `/api/auth/login`                 | –    | Log in                               |
| POST   | `/api/auth/logout`                | –    | Log out                              |
| GET    | `/api/auth/me`                    | –    | Current user (or `null`)             |
| GET    | `/api/quizzes/`                   | –    | List quizzes                         |
| GET    | `/api/quizzes/<id>/`              | –    | Quiz questions + choices             |
| POST   | `/api/quizzes/<id>/submit`        | yes  | Submit answers, get graded result    |
| GET    | `/api/my-results/`                | yes  | Your past attempts                   |

Submit body: `{ "answers": { "<questionId>": <choiceId>, ... } }`

## Project Structure

```
online-testing-system/
├── README.md
├── requirements.txt
├── manage.py
├── config/                  # Django project settings & root URLs
│   ├── settings.py          # SQLite default, MySQL via env vars
│   └── urls.py
├── quiz/                    # Django app
│   ├── models.py            # Quiz, Question, Choice, Attempt, AttemptAnswer
│   ├── views.py             # JSON API (auth, quizzes, grading, results)
│   ├── urls.py
│   ├── admin.py
│   └── management/commands/seed_demo.py
├── templates/index.html     # serves the React app
└── frontend/src/            # React frontend
    ├── app.jsx              # root component, view switching
    ├── api.js               # fetch wrapper for the Django API
    ├── style.css
    └── components/
        ├── AuthForm.jsx     # login / register
        ├── QuizList.jsx     # available quizzes
        ├── QuizPlayer.jsx   # take a quiz + result breakdown
        └── Results.jsx      # my results history
```
