import os
from config import max_char
from google.genai import types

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

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file contents in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File_path is the name of the file we want to work on",
            ),
        },
    ),
)