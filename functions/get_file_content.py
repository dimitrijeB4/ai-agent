import os
from google.genai import types

def get_file_content(working_directory, file_path):
    absolute_working_dir= os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_working_dir, file_path))
    commonpath = os.path.commonpath([absolute_working_dir,target_dir])
    
    if commonpath != absolute_working_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_dir):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    else:
        MAX_CHARS = 10000
        try:
            with open(target_dir, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                
                if f.read(1)!="":
                    file_content_string+=f"[...File {file_path} truncated at {MAX_CHARS} characters]"
                
                return file_content_string

        except Exception as e:
            return f"Error: {e}"

print(get_file_content("calculator", "lorem.txt"))

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="get content of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file",
            ),
        },
    ),
)