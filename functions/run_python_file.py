import os
import subprocess

from google.genai import types

from config import EXECUTION_TIMEOUT_SECONDS
from functions.path_utils import is_within_directory, resolve_path


def run_python_file(working_directory, file_path, args=None):
    if not is_within_directory(working_directory, file_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    absolute_working_directory, absolute_file_path = resolve_path(working_directory, file_path)

    if not os.path.isfile(absolute_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not absolute_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", absolute_file_path]
    if args:
        command.extend(args)

    try:
        completed_process = subprocess.run(
            command,
            cwd=absolute_working_directory,
            capture_output=True,
            text=True,
            timeout=EXECUTION_TIMEOUT_SECONDS,
        )
    except Exception as exc:
        return f"Error: executing Python file: {exc}"

    output_parts = []
    if completed_process.returncode != 0:
        output_parts.append(f"Process exited with code {completed_process.returncode}")
    if completed_process.stdout:
        output_parts.append(f"STDOUT:\n{completed_process.stdout.rstrip()}")
    if completed_process.stderr:
        output_parts.append(f"STDERR:\n{completed_process.stderr.rstrip()}")
    if not completed_process.stdout and not completed_process.stderr:
        output_parts.append("No output produced")
    return "\n".join(output_parts)


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory with optional arguments and returns stdout and stderr.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional command-line arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)
