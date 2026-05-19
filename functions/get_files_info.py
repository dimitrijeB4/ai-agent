import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    absolute_working_dir= os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_working_dir, directory))
    commonpath = os.path.commonpath([absolute_working_dir,target_dir])
    try:
        if commonpath == absolute_working_dir:
            if not os.path.isdir(target_dir):
                return f'Error: "{directory}" is not a directory'
            else:
                files_str=""
                list_of_items = os.listdir(target_dir)
                for item in list_of_items:
                    size =os.path.getsize(os.path.join(target_dir,item))
                    is_dir=os.path.isdir(os.path.join(target_dir,item))
                    files_str=files_str+f"- {item}: file_size={size} bytes, is_dir={is_dir}\n"
                files_str= files_str.rstrip()
                return files_str
        else:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except Exception as e:
        return f"Error: {e}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)