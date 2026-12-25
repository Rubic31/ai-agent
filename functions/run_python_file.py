import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs python file in a specified directory relative to the working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to python file to run, relative to the working directory.",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Optional list of string arguments to pass to the python script.",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_file: str = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'


        command: list[str] = ["python", target_file]

        if args:
            command.extend(args)


        process: subprocess.CompletedProcess = subprocess.run(command, text=True, timeout=30, capture_output=True)

        output_string: str = ""
        if process.returncode != 0:
            output_string += f"Process exited with code {process.returncode}"
        if process.stdout is None and process.stderr is None:
            output_string += "No output produced"
        if process.stdout:
            output_string += f"STDOUT:{process.stdout}"
        if process.stderr:
            output_string += f"STDERR:{process.stderr}"

        return output_string


    except Exception as e:
        return f"Error: executing Python file: {e}"
