import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes file content in a specified directory and file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to write file in, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Name of a file to write content to in the directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        work_dir_abspath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(work_dir_abspath, file_path))

        if os.path.commonpath([work_dir_abspath, target_file]) != os.path.abspath(working_directory):
            print(f'  Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
            return

        if os.path.isdir(target_file):
            print(f'  Error: Cannot write to "{file_path}" as it is a directory')
            return

        # Create missing directories by removing the file name from the path and running 
        # os.makedirs() on the new path
        os.makedirs(("/".join(target_file.split("/")[:-1])), exist_ok=True)

        with open(target_file, "w") as f:
            f.write(content)

        print(f'  Successfully wrote to "{file_path}" ({len(content)} characters written)')
        return f'  Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        print(f"Error: {e}")
        return
