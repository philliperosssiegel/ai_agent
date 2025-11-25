import os
import google.genai.types as types

def get_files_info(working_directory, directory="."):
    try:
        abs_full_path = os.path.abspath(os.path.join(working_directory, directory))
        if (not abs_full_path.startswith(os.path.abspath(working_directory))):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if (not os.path.isdir(abs_full_path)):
            return f'Error: "{directory}" is not a directory'
        
        file_content_str = ""
        for x in os.listdir(abs_full_path):
            file_content_str += f"- {x}: file_size={os.path.getsize(os.path.join(abs_full_path, x))} bytes, is_dir={os.path.isdir(os.path.join(abs_full_path, x))}\n"

        return file_content_str
    except Exception as e:
        # return f"Error encountered during execution of get_files_info function call with working_directory={working_directory}, directory={directory} --> {e}"
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)