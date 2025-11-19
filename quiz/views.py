from django.shortcuts import render, redirect, get_object_or_404
from .models import *

# Create your views here.

def home(request):
    return render(request, 'home.html')

#Get all quizzes
def quiz_list(request):
    quizzes = Quiz.objects.all().order_by('id')
    context = {'quizzes': quizzes}
    return render(request, 'quiz_list.html', context)

def quiz_attempt(request, quiz_id):
    # Get the quiz or return 404
    quiz = get_object_or_404(Quiz, pk=quiz_id)

    if request.method == 'POST':
        score = 0
        total_questions = quiz.questions.count()
        
        # Create user submission
        user_name = request.POST.get('user_name')
        submission = UserSubmission.objects.create(
            quiz=quiz,
            user_name=user_name,
            score=0  
        )
        # Process each answer
        for question in quiz.questions.all():
            answer_id = request.POST.get(f'question_{question.id}')
            if answer_id:
                selected_answer = Answer.objects.get(id=answer_id)
                # Create user answer record
                UserAnswer.objects.create(
                    submission=submission,
                    question=question,
                    answer=selected_answer,
                    is_correct=selected_answer.is_correct
                )
                # Update score if answer is correct
                if selected_answer.is_correct:
                    score += 1
        
        # Calculate percentage and update submission
        final_score = (score / total_questions) * 100
        submission.score = final_score
        submission.save()
        
        return redirect('result', submission_id=submission.id)
    
    context = {
        'quiz': quiz,
        'questions': quiz.questions.all().prefetch_related('answers')
    }
    return render(request, 'quiz_attempt.html', context)

def result(request, submission_id):
    #Get the result of all questions attempted by user
    submission = get_object_or_404(UserSubmission, pk=submission_id)
    user_answers = submission.useranswer_set.all().select_related('question', 'answer')
    
    context = {
        'submission': submission,
        'user_answers': user_answers,
    }
    return render(request, 'result.html', context)

# Get all events
def events(request):
    upc_events = Event.objects.all().order_by('date')
    context = {'upc_events': upc_events}
    return render(request, 'events.html', context)

# Get all quiz attempts
def quiz_attempts_list(request):
    submissions = UserSubmission.objects.all().order_by('id')
    context = {'submissions': submissions}
    return render(request, 'quiz_attempts_list.html', context)

# Get all results
def results_list(request):
    results = UserSubmission.objects.all().order_by('id')
    context = {'results': results}
    return render(request, 'results_list.html', context)

