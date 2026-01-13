from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from .models import Interview
from problems.models import Problem, TestCase
from executor.services import judge_submission, execute_code
from submissions.models import Submission
from executor.tasks import execute_code_task




# Create your views here.
@login_required
def dashboard(request):
    return render(request, "interviews/dashboard.html")


def interview_access(request, token):
    interview = get_object_or_404(Interview, access_token = token)
    if not interview.is_active:
        return render(request, "interviews/inactive.html")
    
    submissions = interview.submissions.order_by("-created_at")
    
    return render(request, "interviews/interview.html",{
        "interview":interview,
        "submissions": submissions
    })

@csrf_exempt
def run_code(request):
    if request.method!= "POST":
        return JsonResponse({"error": "POST required"}, status = 405)

    try:
        data = json.loads(request.body)
        code = data.get("code", "")
        input_data = data.get("input","")

    except json.JSONDecodeError:
        return JsonResponse({"error":"Invalid JSON"}, status = 400)
    
    language = data.get("language", "python")
    
    # Celery part
    # task = execute_code_task.delay(code, input_data, language)
    # return JsonResponse({
    #     "task_id": task.id,
    #     "status": "Queued"
    # })

    stdout, stderr = execute_code(code, input_data, language)

    return JsonResponse({"stdout":stdout, "stderr":stderr})      

@csrf_exempt
def submit_code(request, token):
    if request.method!= "POST":
        return JsonResponse({"error": "POST required"}, status = 405)
    
    interview = get_object_or_404(Interview, access_token = token)
    # problem = Interview.problem

    try:
        data = json.loads(request.body)
        code = data.get("code", "")
        language = data.get("language", "python")

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid Json"}, status = 400)

    test_cases = interview.problem.test_cases.all()

    passed, total, is_correct = judge_submission(code, test_cases, language)

    Submission.objects.create(
        interview = interview,
        code = code,
        status = "PASSED" if is_correct else "FAILED",
        passed = passed,
        total = total
    )

    return JsonResponse({
        "status":"PASSED" if is_correct else "FAILED",
        "passed":passed,
        "total":total
    })    