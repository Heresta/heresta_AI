import os, subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    work_dir_absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(work_dir_absolute_path, file_path))

    valid_target_dir = os.path.commonpath([work_dir_absolute_path, target_file]) == work_dir_absolute_path
    if valid_target_dir is False:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isfile(target_file) is False:
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if file_path.endswith(".py") is False:
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_file]
    if args:
        command.extend(args)
    result = subprocess.run(command, cwd=work_dir_absolute_path, capture_output=True, text=True, timeout=30)
    output_parts = []
    if result.returncode != 0:
        output_parts.append(f'Process exited with code {result.returncode}')
    if not result.stdout and not result.stderr:
        output_parts.append("No output produced")
    else:
        if result.stdout:
            output_parts.append(f"STDOUT: {result.stdout}")
        if result.stderr:
            output_parts.append(f"STDERR: {result.stderr}")
    return "\n".join(output_parts)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments in a specified directory relative to the working directory",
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