import os

import google.genai.types as types

def write_file(working_directory, file_path, content):
    try:
        # abs_full_path = os.path.abspath(os.path.join(working_directory, file_path))
        abs_working_dir = os.path.abspath(working_directory)
        abs_full_path = os.path.abspath(os.path.join(abs_working_dir, file_path))
        if not abs_full_path.startswith(abs_working_dir):
        # if (not abs_full_path.startswith(os.path.abspath(working_directory))):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if (os.path.exists(abs_full_path)):
            print(f'Warning: File already exists at file_path = {file_path}, overwriting file contents')
        
        dir_name = os.path.dirname(abs_full_path)
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name, exist_ok=True)
        with open(abs_full_path, 'w') as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the given content to the specified file within the working directory. Creates parent directories and the file if they don't exist, and overwrites the file if it already exists.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file_path of the file to write to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The string to write to the file.",
            )
        },
        required=['file_path', 'content']
    ),
)