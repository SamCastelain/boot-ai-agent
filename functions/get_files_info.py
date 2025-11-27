import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def _get_entry_info(path, entry):
    full_path = os.path.join(path, entry)

    return f"{entry}: file_size={os.path.getsize(full_path)}, is_dir={os.path.isdir(full_path)}"


def get_files_info(working_directory, directory="."):
    path = os.path.join(working_directory, directory)
    if not os.path.abspath(path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(path):
        return f'Error: "{directory}" is not a directory'

    contents = os.listdir(path)
    try:
        output = map(lambda entry: f"- {_get_entry_info(path, entry)}", contents)
    except Exception as e:
        return f"Error: Exception when getting direntry info: {e}"

    return "\n".join(output)
