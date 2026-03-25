import os


def resolve_path(working_directory, target_path):
    abs_working_directory = os.path.abspath(working_directory)
    abs_target_path = os.path.normpath(os.path.join(abs_working_directory, target_path))
    return abs_working_directory, abs_target_path


def is_within_directory(working_directory, target_path):
    abs_working_directory, abs_target_path = resolve_path(working_directory, target_path)
    try:
        return os.path.commonpath([abs_working_directory, abs_target_path]) == abs_working_directory
    except ValueError:
        return False
