import os
def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        if (not os.path.abspath(full_path).startswith(os.path.abspath(working_directory))):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if (not os.path.isdir(full_path)):
            return f'Error: "{directory}" is not a directory'
        
        file_content_str = ""
        for x in os.listdir(full_path):
            file_content_str += f"- {x}: file_size={os.path.getsize(os.path.join(full_path, x))} bytes, is_dir={os.path.isdir(os.path.join(full_path, x))}\n"

        return file_content_str
    except Exception as e:
        # return f"Error encountered during execution of get_files_info function call with working_directory={working_directory}, directory={directory} --> {e}"
        return f"Error: {e}"