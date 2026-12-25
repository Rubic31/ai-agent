import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory. If looking inside a specific subfolder, pass its name. Default is '.'",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_dir: str = os.path.normpath(os.path.join(working_dir_abs, directory))

        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        file_info: list[str] = []

        for item in os.listdir(target_dir):
            path_to_item: str = os.path.join(target_dir, item)
            file_info.append(f"- {item}: file_size={os.path.getsize(path_to_item)} bytes, is_dir={os.path.isdir(path_to_item)}")

        return "\n".join(file_info)

    except Exception as e:
        return f"Error: {e}"
