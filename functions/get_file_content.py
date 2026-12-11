import os
from config import MAX_CHARS


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the contents of a file specified by its path, relative to the working directory and return the content up to a certain size limit",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path of the file to read, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        # get absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)

        # construct the file path
        file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # check whether the file path is inside the working directory
        valid_file_path = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs
        if not valid_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # check whether the file path exists
        if not os.path.isfile(file_path_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        # return f'Success: "{file_path}" is within the working directory'

        # Read first 10,000 characters from the file
        with open(file_path_abs, "r") as f:
            file_content = f.read(MAX_CHARS)

            # check whether additional characters remain
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content


    except Exception as e:
        return f"Error: {str(e)}"