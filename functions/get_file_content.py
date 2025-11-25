import os
import google.genai.types as types

from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        abs_full_path = os.path.abspath(os.path.join(working_directory, file_path)) 
        if (not abs_full_path.startswith(os.path.abspath(working_directory))):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if (not os.path.isfile(abs_full_path)):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(abs_full_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        
        if (os.path.getsize(abs_full_path) > MAX_CHARS):
            file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        
        return file_content_string
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads the contents of the specified file, truncating to a maximum of {MAX_CHARS} bytes.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file_path of the file to read, relative to the working directory.",
            ),
        },
        required=['file_path']
    ),
)