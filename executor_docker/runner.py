import subprocess
import sys
import tempfile
import os
import time
import json

# language is passed as first argument
language = sys.argv[1]

# code is passed via stdin
raw = sys.stdin.read()

if "<<<INPUT>>>" in raw:
    code,input_data = raw.split("<<<INPUT>>>",1)
    input_data = input_data.replace("\r\n", "\n").strip()
else:
    code = raw
    input_data = ""    

with tempfile.TemporaryDirectory() as temp_dir:

    if language == "python":
        file_path = os.path.join(temp_dir, "main.py")

        with open(file_path, "w") as f:
            f.write(code)

        start = time.perf_counter()

        try:        

            result = subprocess.run(
                ["python3","-u", file_path],
                input=input_data,
                capture_output=True,
                text=True,
                timeout=2
            )
            status = "SUCCESS" if result.returncode == 0 else "RE"
        except subprocess.TimeoutExpired:
            print(json.dumps({
                "status": "TLE",
                "time_ms": "2000",
                "exit_code":None,
                "stdout":"",
                "stderr": "Time Limit Exceeded"
            }),flush= True)
            sys.exit(0)
        end = time.perf_counter()      

    elif language in ("c", "cpp"):
        src = os.path.join(
            temp_dir,
            "main.c" if language == "c" else "main.cpp"
        )
        exe = os.path.join(temp_dir, "a.out")

        with open(src, "w") as f:
            f.write(code)

        compiler = (
            ["gcc", src, "-o", exe]
            if language == "c"
            else ["g++", src, "-o", exe]
        )

        compile_res = subprocess.run(
            compiler,
            capture_output=True,
            text=True,
            timeout=5
        )

        if compile_res.returncode != 0:
            print(compile_res.stderr)
            sys.exit(0)

            start = time.perf_counter()
            try:    

                result = subprocess.run(
                    [exe],
                    input=input_data,
                    capture_output=True,
                    text=True,
                    timeout=2
                )
                status = "SUCCESS" if result.returncode == 0 else "RE"

            except subprocess.TimeoutExpired:
                print(json.dumps({
                "status": "TLE",
                "time_ms": "2000",
                "exit_code":None,
                "stdout":"",
                "stderr": "Time Limit Exceeded"
            }),flush= True)
            sys.exit(0)
        end = time.perf_counter() 



    else:
        print("Unsupported language")
        sys.exit(0)


    
    output = {
        "status": status,
        "time_ms": int((end - start) * 1000),
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr
    }

    print(json.dumps(output), flush=True)

    # Print results
    # print(result.stdout)
    # if result.stderr:
    #     print(result.stderr, file=sys.stderr)
