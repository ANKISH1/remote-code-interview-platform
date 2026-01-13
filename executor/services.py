import subprocess
import tempfile
import os

from problems.models import TestCase
from executor.docker_executor import run_in_docker

# def run_python_code(code: str, input_data: str):
#     with tempfile.NamedTemporaryFile(
#         mode="w",
#         suffix = ".py",
#         delete = False
#     ) as temp_file:
#         temp_file.write(code)
#         file_path = temp_file.name

#     try:
#         result = subprocess.run(
#             ["python", file_path],
#             input = input_data,
#             text = True,
#             capture_output=True,
#             timeout=2
#         )    

#         return result.stdout, result.stderr
    
#     except subprocess.TimeoutExpired:
#         return " ", "Time Limit Exceeded"

#     finally:
#         os.remove(file_path)

# def run_c_cpp_code(code:str, input_data: str, language:str):
#     with tempfile.TemporaryDirectory() as temp_dir:
#         source_file = os.path.join(
#             temp_dir,
#             "main.c" if language == "c" else "main.cpp"
#         )
#         executable = os.path.join(temp_dir, "a.out")

#         with open(source_file, "w") as f:
#             f.write(code)

#         compile_cmd= (
#             ["gcc", source_file, "-o", executable]
#             if language =="c"
#             else["g++", source_file, "-o", executable]
#         )

#         try:
#             compile_result = subprocess.run(
#                 compile_cmd,
#                 capture_output=True,
#                 text=True,
#                 timeout=5
#             )
#             if compile_result.returncode!=0:
#                 return "", compile_result.stderr 

#             run_result = subprocess.run(
#                 [executable],
#                 input=input_data,
#                 text=True,
#                 capture_output=True,
#                 timeout=2 
#             )   

#             return run_result.stdout, run_result.stderr
#         except subprocess.TimeoutExpired:
#             return "", "Time Limit Exceeded"
        
def execute_code(code: str, input_data: str, language:str):
    payload = f"{code}\n<<<INPUT>>>\n{input_data}"
    stdout,stderr =run_in_docker(payload,language)
    return stdout, stderr
    # if language == "python":
    #     return run_python_code(code, input_data)
    # elif language in ("c", "cpp"):
    #     return run_c_cpp_code(code, input_data, language)     
    # else:
    #     return "",f"Unsupported Language: {language}"   

def judge_submission(code: str ,test_cases, language:str):
    passed = 0
    total = len(test_cases)

    for test in test_cases:
        stdout , stderr = execute_code(code, test.input_data, language)
        actual = stdout.strip()
        expected = test.expected_output.strip()

        if stderr:
            return passed, total, False
        
        if actual == expected:
            passed+=1
        else:
            return passed, total, False

    return passed, total, True        