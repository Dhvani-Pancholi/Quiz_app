# Quiz & Events App

A small Django app for quizzes and events. This README explains how to set up the project locally (Windows / PowerShell), run migrations, create a superuser, run the dev server, and insert sample data using the Django shell.

---

## Requirements

- Python 3.10+ (your environment shows Django 5.1.x; Python 3.11/3.12 works too)
- pip
- (optional) Git

This project currently uses Django (see `quiz_event_app/settings.py` — Django 5.1.x was used when the project was scaffolded).

## Quick setup (Windows PowerShell)

Open a PowerShell window in the project root (where `manage.py` lives) and run:

```powershell
# 1) Create & activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Upgrade pip and install Django (or install from requirements if you add one)
python -m pip install --upgrade pip
python -m pip install django==5.1.7

# (Optional) If you add a requirements.txt later:
# python -m pip install -r requirements.txt

# 3) Run migrations
python manage.py makemigrations
python manage.py migrate

# 4) Create a Django superuser (follow prompts)
python manage.py createsuperuser

# 5) Run the dev server
python manage.py runserver
```

Visit the app at http://127.0.0.1:8000/ after the server starts.

---

## Where to look in the project

- App code: `quiz/`
  - Views: `quiz/views.py`
  - Models: `quiz/models.py`
  - Templates: `quiz/templates/`
  - Forms: `quiz/forms.py`
- Project settings: `quiz_event_app/settings.py`
- URLs: `quiz/urls.py` and `quiz_event_app/urls.py`

---

## Useful URLs

- Home: `/`
- Quiz list: `/quiz_list/`
- Start an attempt (replace `:id`): `/quiz_attempt/:id/` (e.g. `/quiz_attempt/1/`)
- View result (replace `:id`): `/result/:id/`
- Events: `/events/`
- Quiz attempts list: `/quiz_attempts/`
- Results list: `/results/`
- Admin: `/admin/` (login with superuser)

---

## Adding Sample Data

### Option 1: Using the Admin Panel (Recommended for beginners)

1. Start the development server:
```powershell
python manage.py runserver
```

2. Visit http://127.0.0.1:8000/admin/ and log in with your superuser account.

3. Add a Quiz:
   - Click on "Quizzes" in the admin panel
   - Click "Add Quiz"
   - Fill in:
     - Title: "General Knowledge"
     - Description: "Test your knowledge with these fun questions!"
   - Click "Save"

4. Add Questions:
   - Go to "Questions"
   - Click "Add Question"
   - For first question:
     - Quiz: Select "General Knowledge"
     - Text: "What is the capital of France?"
     - Question Type: "MCQ"
     - Click "Save"
   - Add another question:
     - Quiz: Select "General Knowledge"
     - Text: "Which number is prime?"
     - Question Type: "MCQ"
     - Click "Save"

5. Add Answers:
   - Go to "Answers"
   - For the first question:
     - Click "Add Answer" three times and add:
       1. Text: "Paris" (check "Is correct")
       2. Text: "London"
       3. Text: "Berlin"
   - For the second question:
     - Click "Add Answer" three times and add:
       1. Text: "4"
       2. Text: "7" (check "Is correct")
       3. Text: "9"

6. Add an Event:
   - Go to "Events"
   - Click "Add Event"
   - Fill in:
     - Title: "Open Quiz Night"
     - Description: "Join us for a friendly quiz night"
     - Date: Select future date and time
     - Location: "Community Hall"
   - Click "Save"

### Option 2: Using Django Shell (Quick inject)

```powershell
python manage.py shell
```

Then paste and run:

```python
from quiz.models import Quiz, Question, Answer, Event

# Create sample quiz
quiz = Quiz.objects.create(title='General Knowledge - Sample', description='Quick 2-question sample quiz')

# Question 1
q1 = Question.objects.create(quiz=quiz, text='What is the capital of France?', question_type='MCQ')
Answer.objects.create(question=q1, text='Paris', is_correct=True)
Answer.objects.create(question=q1, text='London', is_correct=False)
Answer.objects.create(question=q1, text='Berlin', is_correct=False)

# Question 2
q2 = Question.objects.create(quiz=quiz, text='Which number is prime?', question_type='MCQ')
Answer.objects.create(question=q2, text='4', is_correct=False)
Answer.objects.create(question=q2, text='7', is_correct=True)
Answer.objects.create(question=q2, text='9', is_correct=False)

# Create a sample event
Event.objects.create(title='Open Quiz Night', description='Join us for a friendly quiz night', date='2030-01-01T18:00:00Z', location='Community Hall')

print('Sample data created. Quiz id =', quiz.id)
```

After running this, open `/quiz_list/` and you should see the sample quiz.

Notes:
- If your `TIME_ZONE` is local (see `settings.py`), you may want to use a timezone-aware datetime when creating events.
- The `result` and `quiz_attempt` views expect specific IDs; use the printed quiz id when constructing the attempt URL.

---

## Testing Your Setup

After adding sample data (either through admin or shell):

1. Visit http://127.0.0.1:8000/quiz_list/
   - You should see your "General Knowledge" quiz listed

2. Test the quiz flow:
   - Click "Start Quiz" on the General Knowledge quiz
   - Enter a name 
   - Answer both questions
   - Click "Submit Quiz"
   - You'll see your results page with score and correct/incorrect answers

3. Check the admin panel:
   - Go to http://127.0.0.1:8000/admin/
   - Click "User submissions"
   - You should see your quiz attempt listed with the score

4. View all results:
   - Visit http://127.0.0.1:8000/results/
   - Your submission should appear in the list

5. Check events:
   - Visit http://127.0.0.1:8000/events/
   - You should see the "Open Quiz Night" event listed



## Screenshot of Important pages

1. Added_Quiz 

![](static/Screenshot/Added_Quiz.JPG)


2. Added_Question

![](static/Screenshot/Added_Ques.JPG)


3. Added_Answer

![](static/Screenshot/Added_Ans.JPG)


4. Quiz_list

![](static/Screenshot/Quiz_list.JPG)


5. Quiz_attempt

![](static/Screenshot/Quiz_attempt.JPG)


6. Quiz_result 

![](static/Screenshot/Quiz_result.JPG)


7. Events 

![](static/Screenshot/Events.JPG)


