import os
import sys
import subprocess
import google.genai.types as types

def run_python_file(working_directory, file_path, args=[]):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        abs_full_path = os.path.abspath(os.path.join(working_dir_abs, file_path))

        if not os.path.commonpath([working_dir_abs, abs_full_path]) == working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if (not os.path.exists(abs_full_path)):
            return f'Error: File "{file_path}" not found.'
        if (not abs_full_path.endswith(".py")):
            return f'Error: "{file_path}" is not a Python file.'
        
        completed_process = subprocess.run(
                ["python", file_path] + args, #instructed to hardcode "python" instead of using sys.executable
                capture_output=True,
                text=True,
                timeout=30,
                cwd=working_directory
            )

        return_string = f"STDOUT: {completed_process.stdout.rstrip('\n')}\nSTDERR: {completed_process.stderr.rstrip('\n')}"

        if (completed_process.returncode != 0):
            return_string += f"\nProcess exited with code {completed_process.returncode}"
        
        if (not completed_process.stdout and not completed_process.stderr):
            return_string = "No output produced."

        return return_string
        
    # except subprocess.CalledProcessError as e:
    #     return f"STDOUT: {completed_process.stdout}, STDERR: {completed_process.stderr}, Process exited with code {e}"

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the contents of the specified file as a python process.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file_path of the file to be executed, relative to the working directory."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="List of optional input arguments to be passed for running the specified file as a python process."
                ),
            ),
        },
        required=['file_path']
    ),
)