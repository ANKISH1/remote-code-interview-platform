from django.shortcuts import render
from celery.result import AsyncResult
from django.http import JsonResponse
# Create your views here.

def check_execution(request, task_id):
    task = AsyncResult(task_id)
    if task.state == "Pending":
        return JsonResponse({
            "status":"Pending"
        })
    
    if task.state =="Success":
        stdout, stderr = task.result
        return JsonResponse({
            "status":"DONE",
            "stdout": stdout,
            "stderr":stderr
        })
    
    return JsonResponse({
        "status":task.state,
        "error":str(task.info)
    })


