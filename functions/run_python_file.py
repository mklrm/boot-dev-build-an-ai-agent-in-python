import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file in a specified directory and file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to find python file in, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Name of a python file to run from in the directory",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Arguments to pass to the python file",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        work_dir_abspath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(work_dir_abspath, file_path))

        if os.path.commonpath([work_dir_abspath, target_file]) != os.path.abspath(working_directory):
            print(f'  Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
            return

        if not os.path.isfile(target_file):
            print(f'  Error: "{file_path}" does not exist or is not a regular file')
            return

        if not target_file.endswith(".py"):
            print(f'  Error: "{file_path}" is not a Python file')
            return

        command = ["python", target_file]

        if args != None:
            command.extend(args)

        completed_process = subprocess.run(command, cwd=work_dir_abspath, capture_output=True, text=True, timeout=30)

        output = ""

        if completed_process.returncode != 0:
            output = f"Process exited with code {completed_process.returncode}\n"

        if not completed_process.stdout and not completed_process.stderr:
            output = f"{output}No output produced\n"

        if completed_process.stdout:
            output = f"{output}STDOUT: {completed_process.stdout}"

        if completed_process.stderr:
            output = f"{output}STDERR: {completed_process.stderr}"

        return output
    except Exception as e:
        print(f"Error: executing python file: {e}")
        return
