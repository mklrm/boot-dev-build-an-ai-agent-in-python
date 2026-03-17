import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    try:
        work_dir_abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(work_dir_abspath, directory))

        if os.path.commonpath([work_dir_abspath, target_dir]) != os.path.abspath(working_directory):
            print(f'  Error: Cannot list "{directory}" as it is outside the permitted working directory')
            return

        if not os.path.isdir(target_dir):
            print(f'  Error: "{directory}" is not a directory')
            return

        results = []
        for item in os.listdir(target_dir):
            target_item = f"{target_dir}/{item}"
            #print(f"  - {item}: file_size={os.path.getsize(target_item)}, is_dir={os.path.isdir(target_item)}")
            results.append(f"  - {item}: file_size={os.path.getsize(target_item)}, is_dir={os.path.isdir(target_item)}")

        return "\n".join(results)
    except Exception as e:
        print(f"Error: {e}")
        return
