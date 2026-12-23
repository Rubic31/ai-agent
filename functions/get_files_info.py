import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_dir: str = os.path.normpath(os.path.join(working_dir_abs, directory))

        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # return f'Success: "{directory}" is within the working directory'

        file_info: list[str] = []

        for item in os.listdir(target_dir):
            path_to_item: str = os.path.join(target_dir, item)
            file_info.append(f"- {item}: file_size={os.path.getsize(path_to_item)} bytes, is_dir={os.path.isdir(path_to_item)}")

        return "\n".join(file_info)

    except Exception as e:
        return f"Error: {e}"
