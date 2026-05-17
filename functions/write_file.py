import os
from google.genai import types

def write_file(working_directory, file_path, content):
    work_dir_absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(work_dir_absolute_path, file_path))
    valid_target_dir = os.path.commonpath([work_dir_absolute_path, target_file]) == work_dir_absolute_path
    if valid_target_dir is False:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_file) is True:
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    os.makedirs(os.path.dirname(target_file), exist_ok=True)
    with open(target_file, "w") as f:
        f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
schema_write_file = types.FunctionDeclaration(
name="write_file",
description="Write or overwrite files in a specified directory relative to the working directory",
parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="File_path is the name of the file we want to work on",
            ),
        "content": types.Schema(
            type=types.Type.STRING,
            description="Content is what we want to write in the file indicated",
            ),
        },
    ),
)
    
