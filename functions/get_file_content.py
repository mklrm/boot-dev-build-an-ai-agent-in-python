import os
from google.genai import types

MAX_CHARS = 10000

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns file content in a specified directory and file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to find file in, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Name of a file to get content from in the directory",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        work_dir_abspath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(work_dir_abspath, file_path))

        if os.path.commonpath([work_dir_abspath, target_file]) != os.path.abspath(working_directory):
            print(f'  Error: Cannot read "{file_path}" as it is outside the permitted working directory')
            return

        if not os.path.isfile(target_file):
            print(f'  Error: File not found or is not a regular file: "{file_path}"')
            return

        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string
    except Exception as e:
        print(f"  Error: {e}")
        return
