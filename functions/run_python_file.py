import os
import sys
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    try:
        abs_full_path = os.path.abspath(os.path.join(working_directory, file_path))
        if (not abs_full_path.startswith(os.path.abspath(working_directory))):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if (not os.path.exists(abs_full_path)):
            return f'Error: File "{file_path}" not found.'
        if (not abs_full_path.endswith(".py")):
            return f'Error: "{file_path}" is not a Python file.'
        
        completed_process = subprocess.run(
                [sys.executable, file_path] + args,
                capture_output=True,
                text=True,
                timeout=30,
                cwd=working_directory
            )

        return_string = f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"

        if (completed_process.returncode != 0):
            return_string += f"\nProcess exited with code {completed_process.returncode}"
        
        if (not completed_process.stdout and not completed_process.stderr):
            return_string = "No output produced."

        return return_string
        
    # except subprocess.CalledProcessError as e:
    #     return f"STDOUT: {completed_process.stdout}, STDERR: {completed_process.stderr}, Process exited with code {e}"

    except Exception as e:
        return f"Error: executing Python file: {e}"