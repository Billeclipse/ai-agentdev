import os

from google.genai import types

from functions.path_utils import is_within_directory, resolve_path


def get_files_info(working_directory, directory="."):
    if not is_within_directory(working_directory, directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    _, target_directory = resolve_path(working_directory, directory)

    if not os.path.isdir(target_directory):
        return f'Error: "{directory}" is not a directory'

    try:
        entries = []
        for entry_name in sorted(os.listdir(target_directory)):
            entry_path = os.path.join(target_directory, entry_name)
            entries.append(
                f"- {entry_name}: file_size={os.path.getsize(entry_path)} bytes, is_dir={os.path.isdir(entry_path)}"
            )
        return "\n".join(entries)
    except Exception as exc:
        return f"Error: {exc}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If omitted, lists the working directory.",
            ),
        },
    ),
)

