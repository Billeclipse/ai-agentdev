import os

from google.genai import types

from config import MAX_CHARS
from functions.path_utils import is_within_directory, resolve_path


def get_file_content(working_directory, file_path):
    if not is_within_directory(working_directory, file_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    _, target_file_path = resolve_path(working_directory, file_path)

    if not os.path.isfile(target_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_file_path, "r", encoding="utf-8") as file:
            content = file.read()
    except Exception as exc:
        return f"Error: {exc}"

    if len(content) > MAX_CHARS:
        return content[:MAX_CHARS] + f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    return content


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)
