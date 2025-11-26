import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    path = os.path.abspath(os.path.join(working_directory, file_path))
    if not path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(path):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    cmd = ["python", path]
    if args:
        cmd.extend(args)

    try:
        completed = subprocess.run(
            cmd, capture_output=True, cwd=working_directory, timeout=30
        )
        if completed.stdout or completed.stderr:
            result = f"STDOUT: {completed.stdout}\nSTDERR: {completed.stderr}"
        else:
            result = "No output produced."
        if completed.returncode != 0:
            result += f"\nProcess exited with code {completed.returncode}"

        return result
    except Exception as e:
        return f"Error: executing Python file: {e}"
