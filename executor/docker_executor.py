import subprocess

def run_in_docker(code: str,language: str):
    """
    Runs code inside Docker container.
    Returns (stdout, stderr)
    """

    try:
        # if language == "python":
        #     runtime_cmd = ["python", "-u", "-"]
        # elif language == "c":
        #     runtime_cmd = ["c"]
        # elif language == "cpp":
        #     runtime_cmd = ["cpp"]
        # else:
        #     return "", "Unsupported Language"            
        result = subprocess.run(
            [
                "docker", "run", "--rm", "-i",
                "--network", "none",
                "--memory", "256m",
                "--cpus", "0.5",
                "code-executor",
                language
            ],
            input=code,
            text=True,
            capture_output=True,
            timeout=10
        )

        return result.stdout, result.stderr
    

    except subprocess.TimeoutExpired:
        return "", "Time Limit Exceeded"
    

