import os
from config import max_char

def get_file_content(working_directory, file_path):
    work_dir_absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(work_dir_absolute_path, file_path))

    valid_target_dir = os.path.commonpath([work_dir_absolute_path, target_file]) == work_dir_absolute_path
    if valid_target_dir is False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isfile(target_file) is False:
        return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(target_file, "r") as f:
        reading = f.read(max_char)
        if f.read(1) == "":
            return reading
        else:
            reading += f'[...File "{file_path}" truncated at {max_char} characters]'
            return reading