import os
from google.genai import types

def write_file(working_directory, file_path, content):
    absolute_working_dir= os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_working_dir, file_path))
    commonpath = os.path.commonpath([absolute_working_dir,target_dir])
    
    if commonpath != absolute_working_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    elif os.path.isdir(target_dir):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    else:
        try:
            os.makedirs(commonpath,exist_ok=True)
            with open(target_dir,"w") as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
            
        except Exception as e:
            return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path","content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="the path to the file",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content that is written into the file",
            ),

        },
    ),
)