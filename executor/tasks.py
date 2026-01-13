from celery import shared_task
from .docker_executor import run_in_docker
from .services import execute_code

@shared_task
def add(x,y):
    return x+y

@shared_task
def execute_code_task(code: str, input_data: str, language: str):
    return execute_code(code, input_data, language)