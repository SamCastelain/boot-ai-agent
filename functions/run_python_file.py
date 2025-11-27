import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file with arguments if provided, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional arguments to run the file with. List of strings.",
            ),
        },
    ),
)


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
