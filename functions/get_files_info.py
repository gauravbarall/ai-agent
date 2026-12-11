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
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str=".") -> str:
    try:
        # get absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)

        # construct the target directory path
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # check whether the target directory is inside the working directory
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # check whether the target path is actually a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        # return f'Success: "{directory}" is within the working directory'

        # list the contents of the target directory
        contents = os.listdir(target_dir)

        # build formatted string containing each item's metadata
        results = ""
        for item in contents:
            item_path = os.path.join(target_dir, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)

            results += (
                f"- {item}: file_size={file_size} bytes, is_dir={is_dir}\n"
            )
        return results.rstrip()
    
    except Exception as e:
        return f"Error: {str(e)}"

        



