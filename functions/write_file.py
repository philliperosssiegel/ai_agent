import os

def write_file(working_directory, file_path, content):
    try:
        abs_full_path = os.path.abspath(os.path.join(working_directory, file_path)) 
        if (not abs_full_path.startswith(os.path.abspath(working_directory))):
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