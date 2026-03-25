import os

from google.genai import types

from functions.path_utils import is_within_directory, resolve_path


def write_file(working_directory, file_path, content):
    if not is_within_directory(working_directory, file_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    _, target_file_path = resolve_path(working_directory, file_path)

    if os.path.isdir(target_file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        parent_directory = os.path.dirname(target_file_path)
        if parent_directory:
            os.makedirs(parent_directory, exist_ok=True)
        with open(target_file_path, "w", encoding="utf-8") as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as exc:
        return f"Error: {exc}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text to a file within the working directory, creating parent directories if needed.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The full file contents to write.",
            ),
        },
        required=["file_path", "content"],
    ),
)
